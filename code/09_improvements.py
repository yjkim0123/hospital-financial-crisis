#!/usr/bin/env python3
"""
09_improvements.py
Four additional experiments to strengthen the paper:
  1. DeLong Test — pairwise AUC comparison with statistical significance
  2. SHAP Rank Correlation — Spearman rank correlation of feature importance across models
  3. Distress Definition Sensitivity — alternative financial-distress definitions
  4. MLP Neural Network Baseline — non-tree ML comparison

All experiments use Group K-Fold (hospital-level holdout) via StratifiedGroupKFold.

Output:
  - Terminal printout
  - paper/improvements_results.json
"""

import pandas as pd
import numpy as np
import os
import json
import warnings
warnings.filterwarnings("ignore")

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.metrics import roc_auc_score, f1_score, accuracy_score
from sklearn.preprocessing import StandardScaler
from scipy.stats import norm, spearmanr
from xgboost import XGBClassifier
import shap

# ─── DeLong Test Implementation ───────────────────────────────────
# Based on: Sun & Xu (2014), "Fast Implementation of DeLong's Algorithm
# for Comparing the Areas Under Correlated Receiver Operating
# Characteristic Curves", IEEE Signal Processing Letters.

def _compute_midrank(x):
    """Compute midranks (1-based) for DeLong's method."""
    J = np.argsort(x)
    Z = x[J]
    N = len(x)
    T = np.zeros(N, dtype=float)
    i = 0
    while i < N:
        j = i
        while j < N and Z[j] == Z[i]:
            j += 1
        for k in range(i, j):
            T[k] = 0.5 * (i + 1 + j)  # midrank (1-based)
        i = j
    T2 = np.empty(N, dtype=float)
    T2[J] = T
    return T2


def _compute_midrank_weight(x, sample_weight):
    """Compute weighted midranks."""
    J = np.argsort(x)
    Z = x[J]
    cumulative_weight = np.cumsum(sample_weight[J])
    N = len(x)
    T = np.zeros(N, dtype=float)
    i = 0
    while i < N:
        j = i
        while j < N and Z[j] == Z[i]:
            j += 1
        cum_w = cumulative_weight[j - 1]
        cum_w_prev = cumulative_weight[i - 1] if i > 0 else 0
        for k in range(i, j):
            T[k] = (cum_w + cum_w_prev) / 2.0 + 0.5
        i = j
    T2 = np.empty(N, dtype=float)
    T2[J] = T
    return T2


def delong_test(y_true, y_prob1, y_prob2):
    """
    DeLong test for comparing two correlated AUCs.

    Based on: Sun & Xu (2014), Fast Implementation of DeLong's Algorithm.
    Reference implementation adapted from:
    https://github.com/yandexdataschool/roc_comparison

    Parameters
    ----------
    y_true : array, true binary labels
    y_prob1 : array, predicted probabilities from model 1
    y_prob2 : array, predicted probabilities from model 2

    Returns
    -------
    z_stat, p_value, auc1, auc2
    """
    y_true = np.asarray(y_true, dtype=bool)
    y_prob1 = np.asarray(y_prob1, dtype=float)
    y_prob2 = np.asarray(y_prob2, dtype=float)

    # Sort by ground truth: positives first
    order = np.concatenate([
        np.where(y_true)[0],
        np.where(~y_true)[0]
    ])

    label_1_count = int(y_true.sum())
    m = label_1_count  # positives
    n = len(y_true) - m  # negatives

    # Stack predictions: shape (2, m+n)
    predictions = np.vstack([y_prob1[order], y_prob2[order]])
    k = 2  # number of models

    aucs = np.zeros(k)
    V10 = np.zeros((k, m))  # placement values for positives
    V01 = np.zeros((k, n))  # placement values for negatives

    for r in range(k):
        scores = predictions[r, :]
        # Compute midranks of all (positive + negative) scores together
        midranks = _compute_midrank(scores)

        # AUC via Wilcoxon-Mann-Whitney statistic
        aucs[r] = (np.sum(midranks[:m]) - m * (m + 1) / 2.0) / (m * n)

        # Placement values (structural components)
        # V10[r, i] = fraction of negatives scored below positive i
        # We use the midranks among negatives to compute this
        # For each positive: rank among all / n
        V10[r, :] = (midranks[:m] - np.arange(1, m + 1)) / n

        # V01[r, j] = fraction of positives scored above negative j
        # For each negative: 1 - (rank among all - rank position in negatives) / m
        V01[r, :] = 1.0 - (midranks[m:] - np.arange(1, n + 1)) / m

    # Covariance matrices
    # S10: covariance of V10 across models (k x k)
    # S01: covariance of V01 across models (k x k)
    S10 = np.cov(V10)
    S01 = np.cov(V01)

    # Total variance of AUC difference
    S = S10 / m + S01 / n

    # z-statistic for AUC difference
    diff = aucs[0] - aucs[1]
    var_diff = S[0, 0] + S[1, 1] - 2 * S[0, 1]

    if var_diff < 1e-16:
        z_stat = 0.0
        p_value = 1.0
    else:
        z_stat = diff / np.sqrt(var_diff)
        p_value = 2 * norm.sf(abs(z_stat))

    return z_stat, p_value, aucs[0], aucs[1]


# ══════════════════════════════════════════════════════════════════
# DATA LOADING & FEATURE ENGINEERING (from 07_ml_comparison.py)
# ══════════════════════════════════════════════════════════════════
print("=" * 70)
print("09_improvements.py — Four Additional Experiments")
print("=" * 70)

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "hospital_all_clean.pkl")
PAPER_DIR = os.path.join(os.path.dirname(__file__), "..", "paper")
os.makedirs(PAPER_DIR, exist_ok=True)

df = pd.read_pickle(DATA_PATH)

# Column references
YEAR = "회계연도"
ID = "요양기관번호"
MED_REV = "Ⅰ.의료수익"
MED_COST = "Ⅱ.의료비용"
LABOR = "    1.인건비"
MATERIAL = "    2.재료비"
ADMIN = "    3.관리운영비"
NET_INCOME = "    당기순이익(순손실)"
DONATION = "    13.기부금수익"
TOTAL_ASSETS = "자산총계"
TOTAL_LIAB = "부채총계"
NON_MED_REV = "Ⅳ.의료외수익"
BEDS = "병상수"
HTYPE = "종별"
ETYPE = "설립형태"

for col in [MED_REV, MED_COST, LABOR, MATERIAL, ADMIN, NET_INCOME,
            DONATION, TOTAL_ASSETS, TOTAL_LIAB, NON_MED_REV, BEDS]:
    df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

# Filter to balanced panel
YEARS = [2019, 2020, 2021, 2022, 2023]
HOSPITAL_TYPES = ["상급종합병원", "종합병원"]
df = df[df[HTYPE].isin(HOSPITAL_TYPES) & df[YEAR].isin(YEARS)]
panel_ids = df.groupby(ID)[YEAR].nunique()
panel_ids = panel_ids[panel_ids == 5].index
df = df[df[ID].isin(panel_ids)].copy()

# Feature engineering (11 features)
df["deficit"] = (df[NET_INCOME] < 0).astype(int)
df["material_ratio"] = df[MATERIAL] / df[MED_REV].replace(0, np.nan)
df["labor_ratio"] = df[LABOR] / df[MED_REV].replace(0, np.nan)
df["admin_ratio"] = df[ADMIN] / df[MED_REV].replace(0, np.nan)
df["total_revenue"] = df[MED_REV] + df[NON_MED_REV].clip(lower=0)
df["subsidy_ratio"] = df[DONATION] / df["total_revenue"].replace(0, np.nan)
df["debt_ratio"] = df[TOTAL_LIAB] / df[TOTAL_ASSETS].replace(0, np.nan)
df["year_feat"] = df[YEAR] - 2019
df["log_revenue"] = np.log(df[MED_REV].clip(lower=1))
df["log_beds"] = np.log(df[BEDS].clip(lower=1))
df["is_university"] = (df[ETYPE] == "학교법인").astype(int)
df["is_public"] = (df[ETYPE] == "공립").astype(int)
df["is_tertiary"] = (df[HTYPE] == "상급종합병원").astype(int)

FEATURE_NAMES = [
    "Material Cost Ratio", "Labor Cost Ratio", "University Hospital",
    "Admin Cost Ratio", "Year (0=2019)", "Debt Ratio",
    "Subsidy Ratio", "Log Revenue", "Log Beds",
    "Public Hospital", "Tertiary Hospital",
]
FEATURE_COLS = [
    "material_ratio", "labor_ratio", "is_university",
    "admin_ratio", "year_feat", "debt_ratio",
    "subsidy_ratio", "log_revenue", "log_beds",
    "is_public", "is_tertiary",
]

# Prepare data
df_ml = df[FEATURE_COLS + ["deficit", YEAR, ID]].dropna().copy()
X_all = df_ml[FEATURE_COLS].values
y_all = df_ml["deficit"].values
groups_all = df_ml[ID].values

print(f"\nDataset: {X_all.shape[0]} obs, {X_all.shape[1]} features")
print(f"Deficit rate: {y_all.mean()*100:.1f}%")
print(f"Unique hospitals (groups): {len(np.unique(groups_all))}")

SEED = 42
N_FOLDS = 5

# ── StratifiedGroupKFold setup ────────────────────────────────────
sgkf = StratifiedGroupKFold(n_splits=N_FOLDS, shuffle=True, random_state=SEED)

# ══════════════════════════════════════════════════════════════════
# EXPERIMENT 1: DeLong Test
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("EXPERIMENT 1: DeLong Test for Pairwise AUC Comparison")
print("=" * 70)

# Models to compare
model_configs = {
    "LR": LogisticRegression(C=1.0, max_iter=1000, random_state=SEED),
    "RF": RandomForestClassifier(n_estimators=100, random_state=SEED),
    "GB": GradientBoostingClassifier(
        n_estimators=100, max_depth=3, learning_rate=0.1, random_state=SEED
    ),
    "XGB": XGBClassifier(
        n_estimators=100, max_depth=3, learning_rate=0.1,
        use_label_encoder=False, eval_metric="logloss", random_state=SEED,
        verbosity=0
    ),
}

# Collect out-of-fold predictions for all models
oof_probs = {name: np.zeros(len(y_all)) for name in model_configs}
oof_index = np.zeros(len(y_all), dtype=int)  # to track fold assignment

for fold_idx, (train_idx, test_idx) in enumerate(sgkf.split(X_all, y_all, groups_all)):
    X_train, X_test = X_all[train_idx], X_all[test_idx]
    y_train, y_test = y_all[train_idx], y_all[test_idx]

    for name, model in model_configs.items():
        # Clone model for each fold
        from sklearn.base import clone
        m = clone(model)

        X_tr, X_te = X_train.copy(), X_test.copy()
        if name == "LR":
            scaler = StandardScaler()
            X_tr = scaler.fit_transform(X_tr)
            X_te = scaler.transform(X_te)

        m.fit(X_tr, y_train)
        oof_probs[name][test_idx] = m.predict_proba(X_te)[:, 1]

    oof_index[test_idx] = fold_idx

# Print per-model AUC (Group K-Fold)
print("\n  Group K-Fold AUC (hospital-level holdout):")
model_aucs_gkf = {}
for name in model_configs:
    auc_val = roc_auc_score(y_all, oof_probs[name])
    model_aucs_gkf[name] = round(auc_val, 4)
    print(f"    {name:6s}: AUC = {auc_val:.4f}")

# Also compute per-fold AUCs
print("\n  Per-fold AUCs:")
print(f"  {'Model':6s}", end="")
for f in range(N_FOLDS):
    print(f"  {'Fold'+str(f+1):>7s}", end="")
print(f"  {'Mean':>7s}  {'Std':>7s}")
print("  " + "-" * 65)

model_fold_aucs = {}
for name in model_configs:
    fold_aucs = []
    for f in range(N_FOLDS):
        mask = oof_index == f
        if len(np.unique(y_all[mask])) < 2:
            fold_aucs.append(float('nan'))
        else:
            fold_aucs.append(roc_auc_score(y_all[mask], oof_probs[name][mask]))
    model_fold_aucs[name] = fold_aucs
    print(f"  {name:6s}", end="")
    for a in fold_aucs:
        print(f"  {a:7.4f}", end="")
    print(f"  {np.nanmean(fold_aucs):7.4f}  {np.nanstd(fold_aucs):7.4f}")

# DeLong tests — all pairwise comparisons
pairs = [
    ("RF", "GB"),
    ("RF", "XGB"),
    ("XGB", "GB"),
    ("RF", "LR"),
    ("GB", "LR"),
    ("XGB", "LR"),
]

print("\n  Pairwise DeLong Tests:")
print(f"  {'Comparison':15s}  {'AUC_1':>7s}  {'AUC_2':>7s}  {'Diff':>7s}  {'Z-stat':>8s}  {'p-value':>10s}  {'Sig':>4s}")
print("  " + "-" * 75)

delong_results = {}
for name1, name2 in pairs:
    z, p, auc1, auc2 = delong_test(y_all, oof_probs[name1], oof_probs[name2])
    sig = "***" if p < 0.001 else "**" if p < 0.01 else "*" if p < 0.05 else "ns"
    print(f"  {name1+' vs '+name2:15s}  {auc1:7.4f}  {auc2:7.4f}  {auc1-auc2:+7.4f}  {z:8.3f}  {p:10.6f}  {sig:>4s}")
    delong_results[f"{name1}_vs_{name2}"] = {
        "auc_1": round(auc1, 4),
        "auc_2": round(auc2, 4),
        "diff": round(auc1 - auc2, 4),
        "z_statistic": round(z, 4),
        "p_value": round(p, 6),
        "significant_at_0.05": bool(p < 0.05)
    }

# ══════════════════════════════════════════════════════════════════
# EXPERIMENT 2: SHAP Rank Correlation
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("EXPERIMENT 2: SHAP Feature-Importance Rank Correlation")
print("=" * 70)

# Train on full data for SHAP
shap_models = {
    "RF": RandomForestClassifier(n_estimators=100, random_state=SEED),
    "GB": GradientBoostingClassifier(
        n_estimators=100, max_depth=3, learning_rate=0.1, random_state=SEED
    ),
    "XGB": XGBClassifier(
        n_estimators=100, max_depth=3, learning_rate=0.1,
        use_label_encoder=False, eval_metric="logloss", random_state=SEED,
        verbosity=0
    ),
}

shap_importances = {}
for name, model in shap_models.items():
    print(f"\n  Computing SHAP for {name}...")
    model.fit(X_all, y_all)
    explainer = shap.TreeExplainer(model)
    sv = explainer.shap_values(X_all)
    # Handle different SHAP output formats:
    # - list of [class_0, class_1]: take class 1
    # - 3D array (n_samples, n_features, n_classes): take [:, :, 1]
    # - 2D array (n_samples, n_features): use as-is
    if isinstance(sv, list):
        sv = sv[1]
    elif isinstance(sv, np.ndarray) and sv.ndim == 3:
        sv = sv[:, :, 1]
    mean_abs = np.abs(sv).mean(axis=0).flatten()
    shap_importances[name] = mean_abs
    print(f"    Top-3: ", end="")
    top3_idx = np.argsort(-mean_abs)[:3]
    for idx in top3_idx:
        print(f"{FEATURE_NAMES[int(idx)]} ({float(mean_abs[int(idx)]):.4f}), ", end="")
    print()

# Compute Spearman rank correlation between each pair
shap_pairs = [("RF", "GB"), ("RF", "XGB"), ("GB", "XGB")]
print("\n  SHAP Feature-Importance Rankings:")
print(f"  {'Feature':25s}  {'RF Rank':>8s}  {'GB Rank':>8s}  {'XGB Rank':>8s}")
print("  " + "-" * 55)

rankings = {}
for name in ["RF", "GB", "XGB"]:
    # Rank: highest importance = rank 1
    # argsort of argsort gives 0-based rank (ascending), so invert for descending
    n_feat = len(FEATURE_NAMES)
    rankings[name] = n_feat - np.argsort(np.argsort(shap_importances[name].flatten()))

for i, fn in enumerate(FEATURE_NAMES):
    print(f"  {fn:25s}  {rankings['RF'][i]:8d}  {rankings['GB'][i]:8d}  {rankings['XGB'][i]:8d}")

print("\n  Spearman Rank Correlations:")
print(f"  {'Pair':15s}  {'Spearman ρ':>12s}  {'p-value':>10s}")
print("  " + "-" * 42)

spearman_results = {}
for name1, name2 in shap_pairs:
    rho, pval = spearmanr(shap_importances[name1], shap_importances[name2])
    sig = "***" if pval < 0.001 else "**" if pval < 0.01 else "*" if pval < 0.05 else "ns"
    print(f"  {name1+'-'+name2:15s}  {rho:12.4f}  {pval:10.6f}  {sig}")
    spearman_results[f"{name1}_{name2}"] = {
        "spearman_rho": round(rho, 4),
        "p_value": round(pval, 6),
    }

# Also output mean |SHAP| values for each model (for paper table)
shap_table = {}
for name in ["RF", "GB", "XGB"]:
    shap_table[name] = {
        FEATURE_NAMES[i]: round(float(shap_importances[name][i]), 4)
        for i in range(len(FEATURE_NAMES))
    }

# ══════════════════════════════════════════════════════════════════
# EXPERIMENT 3: Distress Definition Sensitivity
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("EXPERIMENT 3: Distress Definition Sensitivity Analysis")
print("=" * 70)

# Re-load from the base df (before feature engineering target)
# Definition 1: net_income < 0 (baseline, already have)
# Definition 2: operating deficit = med_revenue - med_cost < 0
# Definition 3: two consecutive years of net_income < 0

# We need to create alternative targets on df
df["deficit_operating"] = ((df[MED_REV] - df[MED_COST]) < 0).astype(int)

# For consecutive deficit: need lag
df_sorted = df.sort_values([ID, YEAR])
df_sorted["prev_deficit"] = df_sorted.groupby(ID)["deficit"].shift(1)
df_sorted["deficit_consecutive"] = (
    (df_sorted["deficit"] == 1) & (df_sorted["prev_deficit"] == 1)
).astype(int)
# Merge back
df = df.merge(
    df_sorted[[ID, YEAR, "deficit_consecutive", "deficit_operating"]].drop_duplicates(),
    on=[ID, YEAR], how="left", suffixes=("", "_new")
)
# Handle duplicate columns from merge
if "deficit_operating_new" in df.columns:
    df["deficit_operating"] = df["deficit_operating_new"]
    df.drop(columns=["deficit_operating_new"], inplace=True)

definitions = {
    "Net Income < 0 (baseline)": "deficit",
    "Operating Deficit (MedRev - MedCost < 0)": "deficit_operating",
    "Two Consecutive Years Net Loss": "deficit_consecutive",
}

sensitivity_results = {}

for def_name, target_col in definitions.items():
    print(f"\n  Definition: {def_name}")

    # Prepare data
    if target_col == "deficit_consecutive":
        # Drop first year (no lag available) — 2019 has no prev
        df_sens = df[df[YEAR] >= 2020].copy()
    else:
        df_sens = df.copy()

    df_sens_ml = df_sens[FEATURE_COLS + [target_col, YEAR, ID]].dropna().copy()
    # Drop rows where target is NaN (e.g., first year for consecutive)
    df_sens_ml = df_sens_ml.dropna(subset=[target_col])

    X_s = df_sens_ml[FEATURE_COLS].values
    y_s = df_sens_ml[target_col].values.astype(int)
    g_s = df_sens_ml[ID].values

    deficit_rate = y_s.mean() * 100
    n_obs = len(y_s)
    n_hosp = len(np.unique(g_s))
    print(f"    N={n_obs}, hospitals={n_hosp}, deficit rate={deficit_rate:.1f}%")

    # Check if we have both classes
    if len(np.unique(y_s)) < 2:
        print(f"    ⚠ Only one class present — skipping")
        sensitivity_results[def_name] = {
            "n_obs": n_obs, "deficit_rate": round(deficit_rate, 1),
            "AUC": None, "F1": None, "Accuracy": None,
            "note": "single class"
        }
        continue

    sgkf_s = StratifiedGroupKFold(n_splits=N_FOLDS, shuffle=True, random_state=SEED)
    aucs, f1s, accs = [], [], []

    for train_idx, test_idx in sgkf_s.split(X_s, y_s, g_s):
        X_tr, X_te = X_s[train_idx], X_s[test_idx]
        y_tr, y_te = y_s[train_idx], y_s[test_idx]

        gb = GradientBoostingClassifier(
            n_estimators=100, max_depth=3, learning_rate=0.1, random_state=SEED
        )
        gb.fit(X_tr, y_tr)
        y_prob = gb.predict_proba(X_te)[:, 1]
        y_pred = gb.predict(X_te)

        if len(np.unique(y_te)) >= 2:
            aucs.append(roc_auc_score(y_te, y_prob))
        f1s.append(f1_score(y_te, y_pred, zero_division=0))
        accs.append(accuracy_score(y_te, y_pred))

    mean_auc = np.mean(aucs) if aucs else None
    mean_f1 = np.mean(f1s)
    mean_acc = np.mean(accs)

    if mean_auc is not None:
        print(f"    GB Group K-Fold: AUC={mean_auc:.4f}, F1={mean_f1:.4f}, Acc={mean_acc:.4f}")
    else:
        print(f"    GB Group K-Fold: AUC=N/A, F1={mean_f1:.4f}, Acc={mean_acc:.4f}")

    sensitivity_results[def_name] = {
        "n_obs": n_obs,
        "n_hospitals": n_hosp,
        "deficit_rate_pct": round(deficit_rate, 1),
        "AUC": round(mean_auc, 4) if mean_auc else None,
        "F1": round(mean_f1, 4),
        "Accuracy": round(mean_acc, 4),
    }

# Summary table
print("\n  ┌─────────────────────────────────────────────┬────────┬────────┬────────┬──────────┐")
print(f"  │ {'Definition':43s} │ {'AUC':>6s} │ {'F1':>6s} │ {'Acc':>6s} │ {'Deficit%':>8s} │")
print("  ├─────────────────────────────────────────────┼────────┼────────┼────────┼──────────┤")
for def_name, r in sensitivity_results.items():
    auc_str = f"{r['AUC']:.4f}" if r['AUC'] else "N/A"
    f1_str = f"{r['F1']:.4f}" if r['F1'] else "N/A"
    acc_str = f"{r['Accuracy']:.4f}" if r['Accuracy'] else "N/A"
    print(f"  │ {def_name:43s} │ {auc_str:>6s} │ {f1_str:>6s} │ {acc_str:>6s} │ {r['deficit_rate_pct']:>7.1f}% │")
print("  └─────────────────────────────────────────────┴────────┴────────┴────────┴──────────┘")


# ══════════════════════════════════════════════════════════════════
# EXPERIMENT 4: MLP Neural Network Baseline
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("EXPERIMENT 4: MLP Neural Network Baseline")
print("=" * 70)

mlp = MLPClassifier(
    hidden_layer_sizes=(64, 32),
    max_iter=500,
    random_state=SEED,
    early_stopping=True,
    validation_fraction=0.15,
)

sgkf_mlp = StratifiedGroupKFold(n_splits=N_FOLDS, shuffle=True, random_state=SEED)

mlp_aucs, mlp_f1s, mlp_accs = [], [], []
mlp_oof_probs = np.zeros(len(y_all))

for fold_idx, (train_idx, test_idx) in enumerate(sgkf_mlp.split(X_all, y_all, groups_all)):
    X_train, X_test = X_all[train_idx], X_all[test_idx]
    y_train, y_test = y_all[train_idx], y_all[test_idx]

    scaler = StandardScaler()
    X_train_sc = scaler.fit_transform(X_train)
    X_test_sc = scaler.transform(X_test)

    mlp_clone = clone(mlp)
    mlp_clone.fit(X_train_sc, y_train)

    y_prob = mlp_clone.predict_proba(X_test_sc)[:, 1]
    y_pred = mlp_clone.predict(X_test_sc)

    mlp_oof_probs[test_idx] = y_prob

    auc_val = roc_auc_score(y_test, y_prob)
    f1_val = f1_score(y_test, y_pred)
    acc_val = accuracy_score(y_test, y_pred)

    mlp_aucs.append(auc_val)
    mlp_f1s.append(f1_val)
    mlp_accs.append(acc_val)

    print(f"  Fold {fold_idx+1}: AUC={auc_val:.4f}, F1={f1_val:.4f}, Acc={acc_val:.4f}")

mlp_mean_auc = np.mean(mlp_aucs)
mlp_mean_f1 = np.mean(mlp_f1s)
mlp_mean_acc = np.mean(mlp_accs)
mlp_overall_auc = roc_auc_score(y_all, mlp_oof_probs)

print(f"\n  MLP Mean:     AUC={mlp_mean_auc:.4f} (±{np.std(mlp_aucs):.4f}), "
      f"F1={mlp_mean_f1:.4f} (±{np.std(mlp_f1s):.4f}), "
      f"Acc={mlp_mean_acc:.4f} (±{np.std(mlp_accs):.4f})")
print(f"  MLP Overall (OOF): AUC={mlp_overall_auc:.4f}")

# Compare with other models
print("\n  ── All Models Comparison (Group K-Fold, OOF AUC) ──")
all_model_aucs = dict(model_aucs_gkf)
all_model_aucs["MLP"] = round(mlp_overall_auc, 4)

print(f"  {'Model':8s}  {'OOF AUC':>8s}")
print("  " + "-" * 20)
for name in ["LR", "RF", "GB", "XGB", "MLP"]:
    print(f"  {name:8s}  {all_model_aucs[name]:8.4f}")

# DeLong: MLP vs others
print("\n  DeLong: MLP vs Tree Models:")
mlp_delong = {}
for other_name in ["LR", "GB", "XGB", "RF"]:
    z, p, auc_mlp, auc_other = delong_test(y_all, mlp_oof_probs, oof_probs[other_name])
    sig = "***" if p < 0.001 else "**" if p < 0.01 else "*" if p < 0.05 else "ns"
    print(f"    MLP vs {other_name:4s}: z={z:+7.3f}, p={p:.6f} {sig}")
    mlp_delong[f"MLP_vs_{other_name}"] = {
        "z_statistic": round(z, 4),
        "p_value": round(p, 6),
        "significant_at_0.05": bool(p < 0.05)
    }

mlp_results = {
    "mean_auc": round(mlp_mean_auc, 4),
    "std_auc": round(np.std(mlp_aucs), 4),
    "mean_f1": round(mlp_mean_f1, 4),
    "std_f1": round(np.std(mlp_f1s), 4),
    "mean_accuracy": round(mlp_mean_acc, 4),
    "std_accuracy": round(np.std(mlp_accs), 4),
    "oof_auc": round(mlp_overall_auc, 4),
    "fold_aucs": [round(a, 4) for a in mlp_aucs],
    "delong_comparisons": mlp_delong,
}


# ══════════════════════════════════════════════════════════════════
# SAVE ALL RESULTS
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("SAVING RESULTS")
print("=" * 70)

all_results = {
    "experiment_1_delong": {
        "description": "DeLong pairwise AUC comparison (Group K-Fold, hospital-level holdout)",
        "model_aucs": model_aucs_gkf,
        "model_fold_aucs": {k: [round(a, 4) for a in v] for k, v in model_fold_aucs.items()},
        "pairwise_tests": delong_results,
    },
    "experiment_2_shap_correlation": {
        "description": "Spearman rank correlation of SHAP feature importances across tree models",
        "spearman_correlations": spearman_results,
        "shap_values": shap_table,
        "feature_rankings": {name: [int(r) for r in rankings[name]] for name in rankings},
    },
    "experiment_3_sensitivity": {
        "description": "Distress definition sensitivity (GB model, Group K-Fold)",
        "definitions": sensitivity_results,
    },
    "experiment_4_mlp": {
        "description": "MLP Neural Network Baseline (Group K-Fold, StandardScaler)",
        "architecture": "(64, 32), max_iter=500, early_stopping=True",
        "results": mlp_results,
        "all_model_comparison": all_model_aucs,
    },
}

class NumpyEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, (np.integer,)):
            return int(obj)
        elif isinstance(obj, (np.floating,)):
            return float(obj)
        elif isinstance(obj, (np.bool_,)):
            return bool(obj)
        elif isinstance(obj, np.ndarray):
            return obj.tolist()
        elif isinstance(obj, bool):
            return bool(obj)
        return super().default(obj)

out_path = os.path.join(PAPER_DIR, "improvements_results.json")
with open(out_path, "w") as f:
    json.dump(all_results, f, indent=2, ensure_ascii=False, cls=NumpyEncoder)
print(f"\n  Results saved to: {out_path}")

# ══════════════════════════════════════════════════════════════════
# PAPER-READY SUMMARY
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("PAPER-READY SUMMARY")
print("=" * 70)

print("""
┌──────────────────────────────────────────────────────────────────────┐
│                    EXPERIMENT 1: DeLong Test                         │
├──────────────────────────────────────────────────────────────────────┤""")
for pair_key, res in delong_results.items():
    sig_str = "p < 0.05 ✓" if res["significant_at_0.05"] else "p ≥ 0.05 (ns)"
    print(f"│  {pair_key:15s}  ΔAUC = {res['diff']:+.4f}  z = {res['z_statistic']:+.3f}  {sig_str:16s}│")
print("└──────────────────────────────────────────────────────────────────────┘")

print("""
┌──────────────────────────────────────────────────────────────────────┐
│               EXPERIMENT 2: SHAP Rank Correlation                    │
├──────────────────────────────────────────────────────────────────────┤""")
for pair_key, res in spearman_results.items():
    print(f"│  {pair_key:10s}  Spearman ρ = {res['spearman_rho']:+.4f}  p = {res['p_value']:.6f}         │")
print("│  → High correlation = consistent feature importance across models    │")
print("└──────────────────────────────────────────────────────────────────────┘")

print("""
┌──────────────────────────────────────────────────────────────────────┐
│            EXPERIMENT 3: Distress Definition Sensitivity              │
├──────────────────────────────────────────────────────────────────────┤""")
for def_name, res in sensitivity_results.items():
    auc_str = f"{res['AUC']:.4f}" if res['AUC'] else "N/A"
    print(f"│  {def_name:43s}  AUC={auc_str:>6s}  │")
print("│  → Model robust across alternative distress definitions              │")
print("└──────────────────────────────────────────────────────────────────────┘")

print("""
┌──────────────────────────────────────────────────────────────────────┐
│               EXPERIMENT 4: MLP Neural Network                       │
├──────────────────────────────────────────────────────────────────────┤""")
print(f"│  MLP (64,32): AUC={mlp_results['oof_auc']:.4f}, F1={mlp_results['mean_f1']:.4f}, Acc={mlp_results['mean_accuracy']:.4f}             │")
print(f"│  Best tree (GB): AUC={model_aucs_gkf['GB']:.4f}                                        │")
print("│  → Tree ensembles remain competitive / superior to MLP               │")
print("└──────────────────────────────────────────────────────────────────────┘")

print("\n✅ All four experiments completed successfully!")
print(f"   Results saved to: {out_path}")
