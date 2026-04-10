#!/usr/bin/env python3
"""
10_zscore_baseline.py
Compute Altman Z''-score as a baseline comparison for ML models.

Z''-score formula (for non-manufacturing, private firms):
Z'' = 6.56×X1 + 3.26×X2 + 6.72×X3 + 1.05×X4

Where:
- X1 = Working Capital / Total Assets
- X2 = Retained Earnings / Total Assets
- X3 = EBIT / Total Assets (Operating Income)
- X4 = Book Value of Equity / Total Liabilities

Zones:
- Z'' > 2.6 = Safe
- 1.1 < Z'' < 2.6 = Grey zone
- Z'' < 1.1 = Distress

Reference: Altman, E.I. (2002). Revisiting Credit Scoring Models in a Basel II Environment.
"""

import pandas as pd
import numpy as np
import os
import json
from sklearn.metrics import roc_auc_score, f1_score, accuracy_score, confusion_matrix
from sklearn.model_selection import GroupKFold

# ── Paths ──────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "hospital_all_clean.pkl")
OUTPUT_PATH = os.path.join(BASE_DIR, "..", "data", "zscore_results.json")

# ── Load Data ──────────────────────────────────────────────────────
df = pd.read_pickle(DATA_PATH)
print(f"Loaded data: {df.shape}")

# ── Column Mappings ────────────────────────────────────────────────
YEAR = "회계연도"
ID = "요양기관번호"
NAME = "요양기관명"
HTYPE = "종별"
ETYPE = "설립형태"

# Financial items for Z-score
CURRENT_ASSETS = "Ⅰ.유동자산"
CURRENT_LIAB = "Ⅰ.유동부채"
TOTAL_ASSETS = "자산총계"
TOTAL_LIAB = "부채총계"
EQUITY = "자본총계"
RETAINED_EARNINGS = "Ⅳ.이익잉여금(결손금)"  # Accumulated surplus/deficit
OPERATING_INCOME = "Ⅲ.의료이익(손실)"  # Medical profit (EBIT proxy)
NET_INCOME = "    당기순이익(순손실)"

# Convert to numeric
numeric_cols = [CURRENT_ASSETS, CURRENT_LIAB, TOTAL_ASSETS, TOTAL_LIAB, 
                EQUITY, RETAINED_EARNINGS, OPERATING_INCOME, NET_INCOME]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

# ── Filter to balanced panel (2019-2023) ───────────────────────────
YEARS = [2019, 2020, 2021, 2022, 2023]
HOSPITAL_TYPES = ["상급종합병원", "종합병원"]
df = df[df[HTYPE].isin(HOSPITAL_TYPES) & df[YEAR].isin(YEARS)]
panel_ids = df.groupby(ID)[YEAR].nunique()
panel_ids = panel_ids[panel_ids == 5].index
df = df[df[ID].isin(panel_ids)].copy()

print(f"Balanced panel: {df[ID].nunique()} hospitals × {len(YEARS)} years = {len(df)} obs")

# ══════════════════════════════════════════════════════════════════
# Compute Altman Z''-score
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 60)
print("Computing Altman Z''-score")
print("=" * 60)

# X1 = Working Capital / Total Assets
df["working_capital"] = df[CURRENT_ASSETS] - df[CURRENT_LIAB]
df["X1"] = df["working_capital"] / df[TOTAL_ASSETS].replace(0, np.nan)

# X2 = Retained Earnings / Total Assets
# Using accumulated surplus/deficit as proxy for retained earnings
df["X2"] = df[RETAINED_EARNINGS] / df[TOTAL_ASSETS].replace(0, np.nan)

# X3 = EBIT / Total Assets
# Using medical profit (operating income) as EBIT proxy
df["X3"] = df[OPERATING_INCOME] / df[TOTAL_ASSETS].replace(0, np.nan)

# X4 = Book Value of Equity / Total Liabilities
df["X4"] = df[EQUITY] / df[TOTAL_LIAB].replace(0, np.nan)

# Z''-score formula
df["zscore"] = 6.56 * df["X1"] + 3.26 * df["X2"] + 6.72 * df["X3"] + 1.05 * df["X4"]

# Classification zones
df["zscore_zone"] = pd.cut(
    df["zscore"],
    bins=[-np.inf, 1.1, 2.6, np.inf],
    labels=["Distress", "Grey", "Safe"]
)
df["zscore_distress"] = (df["zscore"] < 1.1).astype(int)

# Actual deficit label
df["deficit"] = (df[NET_INCOME] < 0).astype(int)

# ── Summary Statistics ─────────────────────────────────────────────
print("\nZ-score component statistics:")
components = ["X1", "X2", "X3", "X4", "zscore"]
for comp in components:
    vals = df[comp].dropna()
    print(f"  {comp:8s}: mean={vals.mean():8.3f}, std={vals.std():8.3f}, "
          f"min={vals.min():8.3f}, max={vals.max():8.3f}")

print(f"\nZ-score zone distribution:")
zone_counts = df["zscore_zone"].value_counts()
for zone in ["Safe", "Grey", "Distress"]:
    if zone in zone_counts:
        pct = zone_counts[zone] / len(df) * 100
        print(f"  {zone:10s}: {zone_counts[zone]:4d} ({pct:5.1f}%)")

# ══════════════════════════════════════════════════════════════════
# Evaluate Z-score as classifier
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 60)
print("Evaluating Z''-score as Deficit Classifier")
print("=" * 60)

# Filter valid observations
df_valid = df[["zscore", "zscore_distress", "deficit", ID, YEAR]].dropna().copy()
print(f"\nValid observations for evaluation: {len(df_valid)}")
print(f"Deficit rate: {df_valid['deficit'].mean()*100:.1f}%")
print(f"Z-score distress rate: {df_valid['zscore_distress'].mean()*100:.1f}%")

y_true = df_valid["deficit"].values
y_pred_binary = df_valid["zscore_distress"].values
# For AUC, use negative Z-score (lower = more distress)
y_score = -df_valid["zscore"].values

# Overall metrics
auc = roc_auc_score(y_true, y_score)
f1 = f1_score(y_true, y_pred_binary)
acc = accuracy_score(y_true, y_pred_binary)
cm = confusion_matrix(y_true, y_pred_binary)
tn, fp, fn, tp = cm.ravel()
precision = tp / (tp + fp) if (tp + fp) > 0 else 0
recall = tp / (tp + fn) if (tp + fn) > 0 else 0

print(f"\nOverall Performance (Z'' < 1.1 → Distress):")
print(f"  AUC:       {auc:.3f}")
print(f"  F1:        {f1:.3f}")
print(f"  Accuracy:  {acc:.3f}")
print(f"  Precision: {precision:.3f}")
print(f"  Recall:    {recall:.3f}")

print(f"\nConfusion Matrix:")
print(f"  TN={tn}, FP={fp}")
print(f"  FN={fn}, TP={tp}")

# ══════════════════════════════════════════════════════════════════
# Group K-Fold CV (same as ML models)
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 60)
print("Group K-Fold Cross-Validation (matching ML evaluation)")
print("=" * 60)

# Assign group IDs
groups = df_valid[ID].values
y = df_valid["deficit"].values
scores = -df_valid["zscore"].values  # negative for AUC (lower Z = higher distress)
preds_binary = df_valid["zscore_distress"].values

# Group K-Fold with 5 folds
gkf = GroupKFold(n_splits=5)
aucs_gkf, f1s_gkf, accs_gkf = [], [], []

for fold, (train_idx, test_idx) in enumerate(gkf.split(y, y, groups)):
    y_test = y[test_idx]
    score_test = scores[test_idx]
    pred_test = preds_binary[test_idx]
    
    auc_fold = roc_auc_score(y_test, score_test)
    f1_fold = f1_score(y_test, pred_test)
    acc_fold = accuracy_score(y_test, pred_test)
    
    aucs_gkf.append(auc_fold)
    f1s_gkf.append(f1_fold)
    accs_gkf.append(acc_fold)
    
    print(f"  Fold {fold+1}: AUC={auc_fold:.3f}, F1={f1_fold:.3f}, Acc={acc_fold:.3f}")

print(f"\nGroup K-Fold Mean:")
print(f"  AUC:      {np.mean(aucs_gkf):.3f} (±{np.std(aucs_gkf):.3f})")
print(f"  F1:       {np.mean(f1s_gkf):.3f} (±{np.std(f1s_gkf):.3f})")
print(f"  Accuracy: {np.mean(accs_gkf):.3f} (±{np.std(accs_gkf):.3f})")

# ══════════════════════════════════════════════════════════════════
# Temporal Validation (2019-2022 → 2023)
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 60)
print("Temporal Validation (Train 2019-2022, Test 2023)")
print("=" * 60)

train_mask = df_valid[YEAR].isin([2019, 2020, 2021, 2022])
test_mask = df_valid[YEAR] == 2023

y_train = df_valid.loc[train_mask, "deficit"].values
y_test = df_valid.loc[test_mask, "deficit"].values
score_test = -df_valid.loc[test_mask, "zscore"].values
pred_test = df_valid.loc[test_mask, "zscore_distress"].values

print(f"\n  Train: {len(y_train)} obs (2019-2022), deficit rate = {y_train.mean()*100:.1f}%")
print(f"  Test:  {len(y_test)} obs (2023), deficit rate = {y_test.mean()*100:.1f}%")

auc_temp = roc_auc_score(y_test, score_test)
f1_temp = f1_score(y_test, pred_test)
acc_temp = accuracy_score(y_test, pred_test)
cm_temp = confusion_matrix(y_test, pred_test)
tn_t, fp_t, fn_t, tp_t = cm_temp.ravel()
prec_temp = tp_t / (tp_t + fp_t) if (tp_t + fp_t) > 0 else 0
rec_temp = tp_t / (tp_t + fn_t) if (tp_t + fn_t) > 0 else 0

print(f"\n  Temporal Performance (2023 test):")
print(f"    AUC:       {auc_temp:.3f}")
print(f"    F1:        {f1_temp:.3f}")
print(f"    Accuracy:  {acc_temp:.3f}")
print(f"    Precision: {prec_temp:.3f}")
print(f"    Recall:    {rec_temp:.3f}")

# ══════════════════════════════════════════════════════════════════
# Comparison with ML Models
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 60)
print("Comparison with ML Models (from paper)")
print("=" * 60)

ml_results = {
    "XGBoost": {"AUC": 0.842, "F1": 0.708, "Accuracy": 0.771},
    "Gradient Boosting": {"AUC": 0.840, "F1": 0.704, "Accuracy": 0.771},
    "Random Forest": {"AUC": 0.831, "F1": 0.676, "Accuracy": 0.750},
    "Logistic Regression": {"AUC": 0.776, "F1": 0.636, "Accuracy": 0.732},
}

zscore_gkf = {
    "AUC": round(np.mean(aucs_gkf), 3),
    "F1": round(np.mean(f1s_gkf), 3),
    "Accuracy": round(np.mean(accs_gkf), 3),
}

print(f"\n  {'Model':25s}  {'AUC':>6s}  {'F1':>6s}  {'Acc':>6s}")
print("  " + "-" * 50)
zscore_label = 'Z"-score'
print(f"  {zscore_label:25s}  {zscore_gkf['AUC']:.3f}  {zscore_gkf['F1']:.3f}  {zscore_gkf['Accuracy']:.3f}")
for name, metrics in ml_results.items():
    print(f"  {name:25s}  {metrics['AUC']:.3f}  {metrics['F1']:.3f}  {metrics['Accuracy']:.3f}")

print(f"\n  AUC improvement (XGBoost vs Z-score): +{ml_results['XGBoost']['AUC'] - zscore_gkf['AUC']:.3f}")

# ══════════════════════════════════════════════════════════════════
# Save Results
# ══════════════════════════════════════════════════════════════════
results = {
    "zscore_statistics": {
        "mean": round(df["zscore"].mean(), 3),
        "std": round(df["zscore"].std(), 3),
        "min": round(df["zscore"].min(), 3),
        "max": round(df["zscore"].max(), 3),
    },
    "zone_distribution": {
        zone: int(zone_counts.get(zone, 0)) for zone in ["Safe", "Grey", "Distress"]
    },
    "zone_percentages": {
        zone: round(zone_counts.get(zone, 0) / len(df) * 100, 1) for zone in ["Safe", "Grey", "Distress"]
    },
    "overall_performance": {
        "AUC": round(auc, 3),
        "F1": round(f1, 3),
        "Accuracy": round(acc, 3),
        "Precision": round(precision, 3),
        "Recall": round(recall, 3),
    },
    "group_kfold_performance": zscore_gkf,
    "temporal_performance": {
        "AUC": round(auc_temp, 3),
        "F1": round(f1_temp, 3),
        "Accuracy": round(acc_temp, 3),
        "Precision": round(prec_temp, 3),
        "Recall": round(rec_temp, 3),
    },
    "comparison_with_ml": {
        "zscore": zscore_gkf,
        **ml_results,
    },
    "component_statistics": {
        comp: {
            "mean": round(df[comp].mean(), 4),
            "std": round(df[comp].std(), 4),
        } for comp in ["X1", "X2", "X3", "X4"]
    },
    "deficit_rate": round(df_valid["deficit"].mean() * 100, 1),
    "distress_rate": round(df_valid["zscore_distress"].mean() * 100, 1),
    "n_observations": int(len(df_valid)),
}

with open(OUTPUT_PATH, "w") as f:
    json.dump(results, f, indent=2)
print(f"\n  Results saved to: {OUTPUT_PATH}")

print("\n" + "=" * 60)
print("DONE")
print("=" * 60)
