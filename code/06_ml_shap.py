#!/usr/bin/env python3
"""
06_ml_shap.py
Machine learning deficit prediction with SHAP interpretability.
Logistic Regression, Random Forest, Gradient Boosting.
Stratified 5-fold CV, seed=42.

Corresponds to: Paper §IV-F (Experiment 6)
"""

import pandas as pd
import numpy as np
import os
import warnings
warnings.filterwarnings("ignore")

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import roc_auc_score, f1_score, accuracy_score
from sklearn.preprocessing import StandardScaler

# ── Paths & Load ───────────────────────────────────────────────────
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "hospital_all_clean.pkl")
FIG_DIR = os.path.join(os.path.dirname(__file__), "..", "figures")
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

# ── Feature engineering (11 features as in paper) ──────────────────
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

# Feature names matching SHAP plots
FEATURE_NAMES = [
    "Material Cost Ratio",
    "Labor Cost Ratio",
    "University Hospital",
    "Admin Cost Ratio",
    "Year (0=2019)",
    "Debt Ratio",
    "Subsidy Ratio",
    "Log Revenue",
    "Log Beds",
    "Public Hospital",
    "Tertiary Hospital",
]

FEATURE_COLS = [
    "material_ratio",
    "labor_ratio",
    "is_university",
    "admin_ratio",
    "year_feat",
    "debt_ratio",
    "subsidy_ratio",
    "log_revenue",
    "log_beds",
    "is_public",
    "is_tertiary",
]

# ── Prepare data ───────────────────────────────────────────────────
df_ml = df[FEATURE_COLS + ["deficit"]].dropna().copy()
X = df_ml[FEATURE_COLS].values
y = df_ml["deficit"].values

# Rename for display
feature_display = dict(zip(FEATURE_COLS, FEATURE_NAMES))

print(f"ML dataset: {X.shape[0]} obs, {X.shape[1]} features")
print(f"Deficit rate: {y.mean()*100:.1f}%\n")


# ══════════════════════════════════════════════════════════════════
# Cross-validation
# ══════════════════════════════════════════════════════════════════
SEED = 42
N_FOLDS = 5
skf = StratifiedKFold(n_splits=N_FOLDS, shuffle=True, random_state=SEED)

models = {
    "Logistic Regression": LogisticRegression(C=1.0, max_iter=1000, random_state=SEED),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=SEED),
    "Gradient Boosting": GradientBoostingClassifier(
        n_estimators=100, max_depth=3, learning_rate=0.1, random_state=SEED
    ),
}

print("=" * 60)
print("5-Fold Cross-Validation Results")
print("=" * 60)

results = {}
for name, model in models.items():
    aucs, f1s, accs = [], [], []

    for train_idx, test_idx in skf.split(X, y):
        X_train, X_test = X[train_idx], X[test_idx]
        y_train, y_test = y[train_idx], y[test_idx]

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

    mean_auc = np.mean(aucs)
    mean_f1 = np.mean(f1s)
    mean_acc = np.mean(accs)
    results[name] = {"AUC": mean_auc, "F1": mean_f1, "Accuracy": mean_acc}

    print(f"  {name:25s}  AUC={mean_auc:.3f}  F1={mean_f1:.3f}  Acc={mean_acc:.3f}")


# ══════════════════════════════════════════════════════════════════
# Train final GBM on full data for SHAP
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 60)
print("SHAP Analysis (Gradient Boosting, full data)")
print("=" * 60)

gbm = GradientBoostingClassifier(
    n_estimators=100, max_depth=3, learning_rate=0.1, random_state=SEED
)
gbm.fit(X, y)

try:
    import shap

    explainer = shap.TreeExplainer(gbm)
    shap_values = explainer.shap_values(X)

    # Mean absolute SHAP values
    mean_abs_shap = np.abs(shap_values).mean(axis=0)

    print("\n  Feature importance (mean |SHAP|):")
    order = np.argsort(-mean_abs_shap)
    for i in order:
        print(f"    {FEATURE_NAMES[i]:25s}  {mean_abs_shap[i]:.3f}")

    # ── SHAP bar plot ──────────────────────────────────────────────
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    X_df = pd.DataFrame(X, columns=FEATURE_NAMES)

    fig, ax = plt.subplots(figsize=(8, 5))
    shap.summary_plot(shap_values, X_df, plot_type="bar", show=False)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "fig_shap_bar.png"), dpi=300)
    plt.close()
    print("\n  Saved: fig_shap_bar.png")

    # ── SHAP beeswarm plot ─────────────────────────────────────────
    fig, ax = plt.subplots(figsize=(8, 6))
    shap.summary_plot(shap_values, X_df, show=False)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "fig_shap_summary.png"), dpi=300)
    plt.close()
    print("  Saved: fig_shap_summary.png")

except ImportError:
    print("  shap not installed; skipping SHAP analysis.")
    print("  Install with: pip install shap")

# ══════════════════════════════════════════════════════════════════
# Logistic Regression Coefficients
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 60)
print("Logistic Regression Coefficients")
print("=" * 60)

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
lr = LogisticRegression(C=1.0, max_iter=1000, random_state=SEED)
lr.fit(X_scaled, y)

for i in np.argsort(-np.abs(lr.coef_[0])):
    print(f"  {FEATURE_NAMES[i]:25s}  {lr.coef_[0][i]:+.3f}")

print("\nDone.")
