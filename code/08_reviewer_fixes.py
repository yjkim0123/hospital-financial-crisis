#!/usr/bin/env python3
"""
08_reviewer_fixes.py
Address reviewer concerns:
1. Group K-Fold CV (hold out entire hospitals) — fix panel data leakage
2. Logit model comparison — compare with LPM
3. Temporal validation emphasis — already exists, just confirm numbers
"""

import pandas as pd
import numpy as np
import os
import json
import warnings
warnings.filterwarnings("ignore")

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.model_selection import GroupKFold, StratifiedKFold
from sklearn.metrics import roc_auc_score, f1_score, accuracy_score
from sklearn.preprocessing import StandardScaler
import statsmodels.api as sm

# ── Paths & Load ───────────────────────────────────────────────────
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "hospital_all_clean.pkl")
df = pd.read_pickle(DATA_PATH)

# ── Column references (same as 07_ml_comparison.py) ────────────────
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

# ── Filter to balanced panel ───────────────────────────────────────
YEARS = [2019, 2020, 2021, 2022, 2023]
HOSPITAL_TYPES = ["상급종합병원", "종합병원"]
df = df[df[HTYPE].isin(HOSPITAL_TYPES) & df[YEAR].isin(YEARS)]
panel_ids = df.groupby(ID)[YEAR].nunique()
panel_ids = panel_ids[panel_ids == 5].index
df = df[df[ID].isin(panel_ids)].copy()

# ── Feature engineering ────────────────────────────────────────────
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

FEATURE_COLS = [
    "material_ratio", "labor_ratio", "is_university",
    "admin_ratio", "year_feat", "debt_ratio",
    "subsidy_ratio", "log_revenue", "log_beds",
    "is_public", "is_tertiary",
]

FEATURE_NAMES = [
    "Material Cost Ratio", "Labor Cost Ratio", "University Hospital",
    "Admin Cost Ratio", "Year (0=2019)", "Debt Ratio",
    "Subsidy Ratio", "Log Revenue", "Log Beds",
    "Public Hospital", "Tertiary Hospital",
]

df_ml = df[FEATURE_COLS + ["deficit", YEAR, ID]].dropna().copy()
X_all = df_ml[FEATURE_COLS].values
y_all = df_ml["deficit"].values
groups = df_ml[ID].values

print(f"Dataset: {X_all.shape[0]} obs, {len(np.unique(groups))} hospitals")
print(f"Deficit rate: {y_all.mean()*100:.1f}%")

SEED = 42

# ══════════════════════════════════════════════════════════════════
# FIX 1: Group K-Fold CV (hold out entire hospitals)
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("FIX 1: Group K-Fold CV (Hospital-level hold-out)")
print("=" * 70)
print("This prevents within-hospital data leakage.\n")

gkf = GroupKFold(n_splits=5)

models = {
    "Logistic Regression": lambda: LogisticRegression(C=1.0, max_iter=1000, random_state=SEED),
    "Random Forest": lambda: RandomForestClassifier(n_estimators=100, random_state=SEED),
    "Gradient Boosting": lambda: GradientBoostingClassifier(
        n_estimators=100, max_depth=3, learning_rate=0.1, random_state=SEED),
}

try:
    from xgboost import XGBClassifier
    models["XGBoost"] = lambda: XGBClassifier(
        n_estimators=100, max_depth=3, learning_rate=0.1,
        use_label_encoder=False, eval_metric="logloss", random_state=SEED)
except ImportError:
    pass

group_cv_results = {}
print(f"  {'Model':25s}  {'AUC':>6s}  {'F1':>6s}  {'Acc':>6s}")
print("  " + "-" * 50)

for name, model_fn in models.items():
    aucs, f1s, accs = [], [], []
    for train_idx, test_idx in gkf.split(X_all, y_all, groups):
        X_train, X_test = X_all[train_idx], X_all[test_idx]
        y_train, y_test = y_all[train_idx], y_all[test_idx]

        model = model_fn()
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

    group_cv_results[name] = {
        "AUC": round(np.mean(aucs), 3),
        "F1": round(np.mean(f1s), 3),
        "Accuracy": round(np.mean(accs), 3),
    }
    print(f"  {name:25s}  {np.mean(aucs):.3f}  {np.mean(f1s):.3f}  {np.mean(accs):.3f}")

# Compare with random CV
print("\n  Comparison (Random CV → Group CV):")
# Load random CV results
with open(os.path.join(os.path.dirname(__file__), "..", "data", "ml_comparison_results.json")) as f:
    old_results = json.load(f)

for name in group_cv_results:
    if name in old_results["cv_results"]:
        old_auc = old_results["cv_results"][name]["AUC"]
        new_auc = group_cv_results[name]["AUC"]
        diff = new_auc - old_auc
        print(f"  {name:25s}  {old_auc:.3f} → {new_auc:.3f}  (Δ={diff:+.3f})")


# ══════════════════════════════════════════════════════════════════
# FIX 2: Logit vs LPM Comparison (Panel Fixed Effects)
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("FIX 2: Logit vs LPM Comparison (Panel FE)")
print("=" * 70)

# Prepare panel data for regression
df_reg = df_ml.copy()
df_reg["hospital_id"] = df_reg[ID].astype("category").cat.codes

# Create hospital dummies for FE
hospital_dummies = pd.get_dummies(df_reg["hospital_id"], prefix="h", drop_first=True)

# Regression features (same as paper Table 4)
reg_features = ["material_ratio", "labor_ratio", "admin_ratio", "subsidy_ratio",
                "debt_ratio", "log_revenue", "is_university", "is_public", "is_tertiary"]

# Year dummies
for y in [2020, 2021, 2022, 2023]:
    df_reg[f"year_{y}"] = (df_reg[YEAR] == y).astype(int)
year_dummies = [f"year_{y}" for y in [2020, 2021, 2022, 2023]]

X_reg = df_reg[reg_features + year_dummies].copy()
X_reg = sm.add_constant(X_reg)

# Hospital FE dummies (select subset to avoid perfect collinearity)
# For FE: use demeaning approach instead of dummies to avoid convergence issues
print("\n  A. Within-transformation (demeaned) approach:")

# Demean variables by hospital
df_demean = df_reg.copy()
for col in reg_features + year_dummies + ["deficit"]:
    if col in ["is_university", "is_public", "is_tertiary"]:
        continue  # time-invariant, drop in FE
    group_mean = df_demean.groupby(ID)[col].transform("mean")
    df_demean[f"{col}_dm"] = df_demean[col] - group_mean

# Time-varying features only for FE
tv_features = ["material_ratio", "labor_ratio", "admin_ratio", "subsidy_ratio",
               "debt_ratio", "log_revenue"]
tv_dm = [f"{c}_dm" for c in tv_features]
year_dm = [f"{c}_dm" for c in year_dummies]

X_lpm = df_demean[tv_dm + year_dm].copy()
y_lpm = df_demean["deficit_dm"].values

# LPM (OLS on demeaned data)
lpm_model = sm.OLS(y_lpm, X_lpm).fit(cov_type="cluster", cov_kwds={"groups": df_demean[ID]})
print("\n  LPM (Demeaned, Clustered SE):")
print(f"  {'Variable':25s}  {'Coef':>8s}  {'SE':>8s}  {'p':>8s}")
print("  " + "-" * 55)
for var in tv_dm + year_dm:
    coef = lpm_model.params[var]
    se = lpm_model.bse[var]
    p = lpm_model.pvalues[var]
    sig = "***" if p < 0.001 else "**" if p < 0.01 else "*" if p < 0.05 else ""
    print(f"  {var:25s}  {coef:8.4f}  {se:8.4f}  {p:8.4f} {sig}")

# Logit (Conditional Logit / pooled with hospital dummies subset)
print("\n  B. Pooled Logit (with clustered SE):")
X_logit = df_reg[reg_features + year_dummies].copy()
X_logit = sm.add_constant(X_logit)
y_logit = df_reg["deficit"].values

try:
    logit_model = sm.Logit(y_logit, X_logit).fit(
        disp=0, maxiter=100,
        cov_type="cluster", cov_kwds={"groups": df_reg[ID]}
    )
    print(f"\n  {'Variable':25s}  {'Coef':>8s}  {'SE':>8s}  {'p':>8s}  {'ME':>8s}")
    print("  " + "-" * 65)

    # Marginal effects at means
    me = logit_model.get_margeff(at="mean")

    for i, var in enumerate(reg_features + year_dummies):
        coef = logit_model.params[var]
        se = logit_model.bse[var]
        p = logit_model.pvalues[var]
        me_val = me.margeff[i]
        sig = "***" if p < 0.001 else "**" if p < 0.01 else "*" if p < 0.05 else ""
        print(f"  {var:25s}  {coef:8.4f}  {se:8.4f}  {p:8.4f}  {me_val:8.4f} {sig}")

    logit_results = {
        "converged": True,
        "pseudo_r2": round(logit_model.prsquared, 4),
        "log_likelihood": round(logit_model.llf, 1),
        "coefficients": {},
        "marginal_effects": {},
    }
    for var in reg_features + year_dummies:
        logit_results["coefficients"][var] = {
            "coef": round(float(logit_model.params[var]), 4),
            "se": round(float(logit_model.bse[var]), 4),
            "p": round(float(logit_model.pvalues[var]), 4),
        }
    for i, var in enumerate(reg_features + year_dummies):
        logit_results["marginal_effects"][var] = round(float(me.margeff[i]), 4)

    print(f"\n  Pseudo R²: {logit_model.prsquared:.4f}")
    print(f"  Log-likelihood: {logit_model.llf:.1f}")

except Exception as e:
    print(f"  Logit failed: {e}")
    logit_results = {"converged": False, "error": str(e)}


# ══════════════════════════════════════════════════════════════════
# SAVE RESULTS
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("SAVING RESULTS")
print("=" * 70)

results = {
    "group_cv_results": group_cv_results,
    "logit_results": logit_results,
}

out_path = os.path.join(os.path.dirname(__file__), "..", "data", "reviewer_fix_results.json")
with open(out_path, "w") as f:
    json.dump(results, f, indent=2, default=str)
print(f"  Saved to: {out_path}")

# Also update ml_comparison_results.json with group CV
old_results["group_cv_results"] = group_cv_results
with open(os.path.join(os.path.dirname(__file__), "..", "data", "ml_comparison_results.json"), "w") as f:
    json.dump(old_results, f, indent=2)
print("  Updated ml_comparison_results.json with group_cv_results")

print("\nDone.")
