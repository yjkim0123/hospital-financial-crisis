#!/usr/bin/env python3
"""
07_ml_comparison.py
Machine Learning Financial Distress Classification with Temporal Validation
and Econometric-ML Comparison via SHAP.

This script extends the baseline ML analysis (06_ml_shap.py) with:
1. Temporal train/test split (2019-2022 → 2023) for prospective evaluation
2. Additional models: XGBoost, plus baseline comparisons
3. SHAP-based feature importance compared with panel FE regression coefficients
4. Feature ablation study

Corresponds to: Paper §III-H, §IV-G (Experiments 7-8)
"""

import pandas as pd
import numpy as np
import os
import json
import warnings
warnings.filterwarnings("ignore")

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import (roc_auc_score, f1_score, accuracy_score,
                             classification_report, confusion_matrix)
from sklearn.preprocessing import StandardScaler

# ── Paths & Load ───────────────────────────────────────────────────
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "hospital_all_clean.pkl")
FIG_DIR = os.path.join(os.path.dirname(__file__), "..", "figures")
os.makedirs(FIG_DIR, exist_ok=True)

df = pd.read_pickle(DATA_PATH)

# ── Column references ──────────────────────────────────────────────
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

# ── Filter to balanced panel (2019-2023) ───────────────────────────
YEARS = [2019, 2020, 2021, 2022, 2023]
HOSPITAL_TYPES = ["상급종합병원", "종합병원"]
df = df[df[HTYPE].isin(HOSPITAL_TYPES) & df[YEAR].isin(YEARS)]
panel_ids = df.groupby(ID)[YEAR].nunique()
panel_ids = panel_ids[panel_ids == 5].index
df = df[df[ID].isin(panel_ids)].copy()

# ── Feature engineering (11 features) ──────────────────────────────
df["deficit"] = (df[NET_INCOME] < 0).astype(int)
df["material_ratio"] = df[MATERIAL] / df[MED_REV].replace(0, np.nan)
df["labor_ratio"] = df[LABOR] / df[MED_REV].replace(0, np.nan)
df["admin_ratio"] = df[ADMIN] / df[MED_REV].replace(0, np.nan)
df["total_revenue"] = df[MED_REV] + df[NON_MED_REV].clip(lower=0)
df["subsidy_ratio"] = df[DONATION] / df["total_revenue"].replace(0, np.nan)
df["debt_ratio"] = df[TOTAL_LIAB] / df[TOTAL_ASSETS].replace(0, np.nan)
df["year_feat"] = df[YEAR] - 2019  # 0..4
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

# ── Prepare data ───────────────────────────────────────────────────
df_ml = df[FEATURE_COLS + ["deficit", YEAR]].dropna().copy()
X_all = df_ml[FEATURE_COLS].values
y_all = df_ml["deficit"].values

print(f"Full dataset: {X_all.shape[0]} obs, {X_all.shape[1]} features")
print(f"Overall deficit rate: {y_all.mean()*100:.1f}%")

# ══════════════════════════════════════════════════════════════════
# PART 1: 5-Fold Cross-Validation (expanded models)
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("PART 1: 5-Fold Cross-Validation (All Models)")
print("=" * 70)

SEED = 42
N_FOLDS = 5
skf = StratifiedKFold(n_splits=N_FOLDS, shuffle=True, random_state=SEED)

# Try to import XGBoost
try:
    from xgboost import XGBClassifier
    has_xgb = True
except ImportError:
    has_xgb = False
    print("  [Note] XGBoost not available; using scikit-learn models only.")

models_cv = {
    "Logistic Regression": LogisticRegression(C=1.0, max_iter=1000, random_state=SEED),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=SEED),
    "Gradient Boosting": GradientBoostingClassifier(
        n_estimators=100, max_depth=3, learning_rate=0.1, random_state=SEED
    ),
}
if has_xgb:
    models_cv["XGBoost"] = XGBClassifier(
        n_estimators=100, max_depth=3, learning_rate=0.1,
        use_label_encoder=False, eval_metric="logloss", random_state=SEED
    )

cv_results = {}
print(f"\n  {'Model':25s}  {'AUC':>6s}  {'F1':>6s}  {'Acc':>6s}")
print("  " + "-" * 50)

for name, model in models_cv.items():
    aucs, f1s, accs = [], [], []
    for train_idx, test_idx in skf.split(X_all, y_all):
        X_train, X_test = X_all[train_idx], X_all[test_idx]
        y_train, y_test = y_all[train_idx], y_all[test_idx]

        if name == "Logistic Regression":
            scaler = StandardScaler()
            X_train = scaler.fit_transform(X_train)
            X_test = scaler.transform(X_test)

        model.fit(X_train, y_train)
        y_prob = model.predict_proba(X_test)[:, 1]
        y_pred = model.predict(X_test)

        aucs.append(roc_auc_score(y_test, y_prob))
        f1s.append(f1_score(y_test, y_pred))
        accs.append(accuracy_score(y_test, y_pred))

    cv_results[name] = {
        "AUC": round(np.mean(aucs), 3),
        "F1": round(np.mean(f1s), 3),
        "Accuracy": round(np.mean(accs), 3),
    }
    print(f"  {name:25s}  {np.mean(aucs):.3f}  {np.mean(f1s):.3f}  {np.mean(accs):.3f}")


# ══════════════════════════════════════════════════════════════════
# PART 2: Temporal Train/Test Split (2019-2022 → 2023)
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("PART 2: Temporal Validation (Train 2019-2022, Test 2023)")
print("=" * 70)

train_mask = df_ml[YEAR].isin([2019, 2020, 2021, 2022])
test_mask = df_ml[YEAR] == 2023

X_train_temp = df_ml.loc[train_mask, FEATURE_COLS].values
y_train_temp = df_ml.loc[train_mask, "deficit"].values
X_test_temp = df_ml.loc[test_mask, FEATURE_COLS].values
y_test_temp = df_ml.loc[test_mask, "deficit"].values

print(f"\n  Train: {X_train_temp.shape[0]} obs (2019-2022), deficit rate = {y_train_temp.mean()*100:.1f}%")
print(f"  Test:  {X_test_temp.shape[0]} obs (2023),      deficit rate = {y_test_temp.mean()*100:.1f}%")

models_temporal = {
    "Logistic Regression": LogisticRegression(C=1.0, max_iter=1000, random_state=SEED),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=SEED),
    "Gradient Boosting": GradientBoostingClassifier(
        n_estimators=100, max_depth=3, learning_rate=0.1, random_state=SEED
    ),
}
if has_xgb:
    models_temporal["XGBoost"] = XGBClassifier(
        n_estimators=100, max_depth=3, learning_rate=0.1,
        use_label_encoder=False, eval_metric="logloss", random_state=SEED
    )

temporal_results = {}
print(f"\n  {'Model':25s}  {'AUC':>6s}  {'F1':>6s}  {'Acc':>6s}  {'Prec':>6s}  {'Rec':>6s}")
print("  " + "-" * 65)

for name, model in models_temporal.items():
    X_tr = X_train_temp.copy()
    X_te = X_test_temp.copy()

    if name == "Logistic Regression":
        scaler = StandardScaler()
        X_tr = scaler.fit_transform(X_tr)
        X_te = scaler.transform(X_te)

    model.fit(X_tr, y_train_temp)
    y_prob = model.predict_proba(X_te)[:, 1]
    y_pred = model.predict(X_te)

    auc = roc_auc_score(y_test_temp, y_prob)
    f1 = f1_score(y_test_temp, y_pred)
    acc = accuracy_score(y_test_temp, y_pred)
    cm = confusion_matrix(y_test_temp, y_pred)
    tp = cm[1, 1]
    fp = cm[0, 1]
    fn = cm[1, 0]
    prec = tp / (tp + fp) if (tp + fp) > 0 else 0
    rec = tp / (tp + fn) if (tp + fn) > 0 else 0

    temporal_results[name] = {
        "AUC": round(auc, 3),
        "F1": round(f1, 3),
        "Accuracy": round(acc, 3),
        "Precision": round(prec, 3),
        "Recall": round(rec, 3),
    }
    print(f"  {name:25s}  {auc:.3f}  {f1:.3f}  {acc:.3f}  {prec:.3f}  {rec:.3f}")

# ══════════════════════════════════════════════════════════════════
# PART 3: Baseline Comparisons (Feature Ablation)
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("PART 3: Baseline Comparisons (5-Fold CV)")
print("=" * 70)

baseline_configs = {
    "Year only": ["year_feat"],
    "Material ratio only": ["material_ratio"],
    "Year + Material ratio": ["year_feat", "material_ratio"],
    "Cost ratios only (3)": ["material_ratio", "labor_ratio", "admin_ratio"],
    "All 11 features": FEATURE_COLS,
}

print(f"\n  {'Configuration':30s}  {'AUC':>6s}  {'F1':>6s}")
print("  " + "-" * 45)

baseline_results = {}
for config_name, feat_cols in baseline_configs.items():
    feat_idx = [FEATURE_COLS.index(c) for c in feat_cols]
    aucs, f1s = [], []

    for train_idx, test_idx in skf.split(X_all, y_all):
        X_tr = X_all[train_idx][:, feat_idx]
        X_te = X_all[test_idx][:, feat_idx]
        y_tr, y_te = y_all[train_idx], y_all[test_idx]

        gbm = GradientBoostingClassifier(
            n_estimators=100, max_depth=3, learning_rate=0.1, random_state=SEED
        )
        gbm.fit(X_tr, y_tr)
        y_prob = gbm.predict_proba(X_te)[:, 1]
        y_pred = gbm.predict(X_te)

        aucs.append(roc_auc_score(y_te, y_prob))
        f1s.append(f1_score(y_te, y_pred))

    baseline_results[config_name] = {
        "AUC": round(np.mean(aucs), 3),
        "F1": round(np.mean(f1s), 3),
    }
    print(f"  {config_name:30s}  {np.mean(aucs):.3f}  {np.mean(f1s):.3f}")


# ══════════════════════════════════════════════════════════════════
# PART 4: SHAP on Temporal Model + Comparison with Panel FE
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("PART 4: SHAP Analysis — Temporal GBM & Econometric Comparison")
print("=" * 70)

# Train GBM on full data for SHAP (consistent with existing analysis)
gbm_full = GradientBoostingClassifier(
    n_estimators=100, max_depth=3, learning_rate=0.1, random_state=SEED
)
gbm_full.fit(X_all, y_all)

# Train temporal GBM for temporal SHAP
gbm_temporal = GradientBoostingClassifier(
    n_estimators=100, max_depth=3, learning_rate=0.1, random_state=SEED
)
gbm_temporal.fit(X_train_temp, y_train_temp)

try:
    import shap
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    # SHAP on full model
    explainer_full = shap.TreeExplainer(gbm_full)
    shap_values_full = explainer_full.shap_values(X_all)
    mean_abs_shap_full = np.abs(shap_values_full).mean(axis=0)

    # SHAP on temporal model (evaluated on test set)
    explainer_temp = shap.TreeExplainer(gbm_temporal)
    shap_values_temp = explainer_temp.shap_values(X_test_temp)
    mean_abs_shap_temp = np.abs(shap_values_temp).mean(axis=0)

    print("\n  Feature importance comparison (mean |SHAP|):")
    print(f"  {'Feature':25s}  {'Full CV':>8s}  {'Temporal':>8s}")
    print("  " + "-" * 45)
    order = np.argsort(-mean_abs_shap_full)
    for i in order:
        print(f"  {FEATURE_NAMES[i]:25s}  {mean_abs_shap_full[i]:8.3f}  {mean_abs_shap_temp[i]:8.3f}")

    # ── Panel FE coefficients for comparison ──
    # From paper Table 4, Model 1 (FE regression with all controls)
    fe_coefficients = {
        "Material Cost Ratio": 1.6796,
        "Labor Cost Ratio": 0.1356,
        "Admin Cost Ratio": 0.0,  # not separately reported
        "Subsidy Ratio": -0.1913,
        "Debt Ratio": 0.0130,
        "Log Revenue": -0.1273,
        "Year (0=2019)": 0.0822,  # avg year effect
    }

    # ── Create comparison figure ──
    fig, axes = plt.subplots(1, 3, figsize=(16, 6))

    # Panel (a): SHAP bar chart (full CV)
    sorted_idx = np.argsort(mean_abs_shap_full)
    axes[0].barh(range(len(FEATURE_NAMES)),
                 mean_abs_shap_full[sorted_idx], color="#1f77b4")
    axes[0].set_yticks(range(len(FEATURE_NAMES)))
    axes[0].set_yticklabels([FEATURE_NAMES[i] for i in sorted_idx], fontsize=9)
    axes[0].set_xlabel("Mean |SHAP value|", fontsize=10)
    axes[0].set_title("(a) SHAP Importance\n(5-Fold CV)", fontsize=11, fontweight="bold")

    # Panel (b): SHAP on temporal test set
    sorted_idx_t = np.argsort(mean_abs_shap_temp)
    axes[1].barh(range(len(FEATURE_NAMES)),
                 mean_abs_shap_temp[sorted_idx_t], color="#ff7f0e")
    axes[1].set_yticks(range(len(FEATURE_NAMES)))
    axes[1].set_yticklabels([FEATURE_NAMES[i] for i in sorted_idx_t], fontsize=9)
    axes[1].set_xlabel("Mean |SHAP value|", fontsize=10)
    axes[1].set_title("(b) SHAP Importance\n(Temporal: 2023 test)", fontsize=11, fontweight="bold")

    # Panel (c): Comparison — SHAP rank vs FE coefficient sign/significance
    # Normalize SHAP to [0,1] for comparison
    shap_norm = mean_abs_shap_full / mean_abs_shap_full.max()
    # FE coefficients normalized
    fe_vals = np.array([fe_coefficients.get(FEATURE_NAMES[i], 0) for i in range(len(FEATURE_NAMES))])
    fe_norm = np.abs(fe_vals) / np.abs(fe_vals).max() if np.abs(fe_vals).max() > 0 else np.abs(fe_vals)

    # Compare only features present in both
    compare_features = []
    compare_shap = []
    compare_fe = []
    for i, fn in enumerate(FEATURE_NAMES):
        if fn in fe_coefficients and fe_coefficients[fn] != 0:
            compare_features.append(fn)
            compare_shap.append(shap_norm[i])
            compare_fe.append(fe_norm[i])

    x_pos = np.arange(len(compare_features))
    width = 0.35
    axes[2].bar(x_pos - width/2, compare_shap, width, label="ML (SHAP)", color="#1f77b4", alpha=0.8)
    axes[2].bar(x_pos + width/2, compare_fe, width, label="Panel FE (|coef|)", color="#2ca02c", alpha=0.8)
    axes[2].set_xticks(x_pos)
    axes[2].set_xticklabels(compare_features, rotation=45, ha="right", fontsize=8)
    axes[2].set_ylabel("Normalized importance", fontsize=10)
    axes[2].set_title("(c) ML vs Econometric\nFeature Importance", fontsize=11, fontweight="bold")
    axes[2].legend(fontsize=9)

    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "fig_ml_comparison.png"), dpi=300, bbox_inches="tight")
    plt.close()
    print("\n  Saved: fig_ml_comparison.png")

    # ── SHAP beeswarm for temporal model ──
    X_test_df = pd.DataFrame(X_test_temp, columns=FEATURE_NAMES)
    fig, ax = plt.subplots(figsize=(8, 6))
    shap.summary_plot(shap_values_temp, X_test_df, show=False)
    plt.title("SHAP Values — Temporal Model (Test: 2023)", fontsize=11)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "fig_shap_temporal.png"), dpi=300, bbox_inches="tight")
    plt.close()
    print("  Saved: fig_shap_temporal.png")

except ImportError:
    print("  shap not installed; skipping SHAP analysis.")
    print("  Install with: pip install shap")
    mean_abs_shap_full = None
    mean_abs_shap_temp = None

# ══════════════════════════════════════════════════════════════════
# PART 5: Summary & JSON output
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)

summary = {
    "cv_results": cv_results,
    "temporal_results": temporal_results,
    "baseline_results": baseline_results,
}
if mean_abs_shap_full is not None:
    summary["shap_full"] = {FEATURE_NAMES[i]: round(float(mean_abs_shap_full[i]), 3)
                            for i in range(len(FEATURE_NAMES))}
    summary["shap_temporal"] = {FEATURE_NAMES[i]: round(float(mean_abs_shap_temp[i]), 3)
                                for i in range(len(FEATURE_NAMES))}

out_path = os.path.join(os.path.dirname(__file__), "..", "data", "ml_comparison_results.json")
with open(out_path, "w") as f:
    json.dump(summary, f, indent=2)
print(f"\n  Results saved to: {out_path}")

# Print key findings for paper
print("\n  KEY FINDINGS FOR PAPER:")
print(f"  - Best CV AUC: {cv_results['Gradient Boosting']['AUC']} (GBM)")
gbm_temp_auc = temporal_results['Gradient Boosting']['AUC']
print(f"  - Temporal AUC (GBM, 2023 test): {gbm_temp_auc}")
print(f"  - Year-only baseline AUC: {baseline_results['Year only']['AUC']}")
print(f"  - Material-only baseline AUC: {baseline_results['Material ratio only']['AUC']}")
print(f"  - Full 11-feature AUC: {baseline_results['All 11 features']['AUC']}")
print(f"  - Incremental AUC from features beyond year: "
      f"{baseline_results['All 11 features']['AUC'] - baseline_results['Year only']['AUC']:+.3f}")

print("\nDone.")
