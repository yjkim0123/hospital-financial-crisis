#!/usr/bin/env python3
"""
03_panel_fe.py
Panel fixed effects regression with clustered standard errors.
Models 1-4 as described in the paper.

Corresponds to: Paper §IV-C (Experiment 3)
"""

import pandas as pd
import numpy as np
import statsmodels.api as sm
from statsmodels.regression.linear_model import PanelOLS
import os
import warnings
warnings.filterwarnings("ignore")

# ── Paths & Load ───────────────────────────────────────────────────
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "hospital_all_clean.pkl")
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

# Ensure numeric
for col in [MED_REV, MED_COST, LABOR, MATERIAL, ADMIN, NET_INCOME,
            DONATION, TOTAL_ASSETS, TOTAL_LIAB, NON_MED_REV]:
    df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

# ── Filter to balanced panel (2019-2023) ───────────────────────────
YEARS = [2019, 2020, 2021, 2022, 2023]
HOSPITAL_TYPES = ["상급종합병원", "종합병원"]
df = df[df["종별"].isin(HOSPITAL_TYPES) & df[YEAR].isin(YEARS)]
panel_ids = df.groupby(ID)[YEAR].nunique()
panel_ids = panel_ids[panel_ids == 5].index
df = df[df[ID].isin(panel_ids)].copy()

# ── Construct variables ────────────────────────────────────────────
df["deficit"] = (df[NET_INCOME] < 0).astype(int)
df["ni_margin"] = df[NET_INCOME] / (df[MED_REV] + df[NON_MED_REV].clip(lower=0))
df["labor_ratio"] = df[LABOR] / df[MED_REV].replace(0, np.nan)
df["material_ratio"] = df[MATERIAL] / df[MED_REV].replace(0, np.nan)
df["admin_ratio"] = df[ADMIN] / df[MED_REV].replace(0, np.nan)
df["total_revenue"] = df[MED_REV] + df[NON_MED_REV].clip(lower=0)
df["subsidy_ratio"] = df[DONATION] / df["total_revenue"].replace(0, np.nan)
df["debt_ratio"] = df[TOTAL_LIAB] / df[TOTAL_ASSETS].replace(0, np.nan)
df["log_revenue"] = np.log(df[MED_REV].clip(lower=1))

# Year dummies (2019 = reference)
for y in [2020, 2021, 2022, 2023]:
    df[f"year_{y}"] = (df[YEAR] == y).astype(int)

# Period dummies
df["covid_subsidy"] = df[YEAR].isin([2020, 2021, 2022]).astype(int)
df["post_subsidy"] = (df[YEAR] == 2023).astype(int)

# Establishment type dummies
df["is_public"] = (df["설립형태"] == "공립").astype(int)
df["is_university"] = (df["설립형태"] == "학교법인").astype(int)

# Set multi-index for panel
df = df.set_index([ID, YEAR])

# Drop NaN rows
controls = ["labor_ratio", "material_ratio", "admin_ratio",
            "subsidy_ratio", "debt_ratio", "log_revenue"]
df = df.dropna(subset=controls + ["deficit", "ni_margin"])

print(f"Panel: {df.index.get_level_values(0).nunique()} hospitals, {len(df)} obs\n")


# ══════════════════════════════════════════════════════════════════
# Helper: Run panel FE with clustered SEs
# ══════════════════════════════════════════════════════════════════
def run_fe(y_var, x_vars, label=""):
    """Run entity fixed effects OLS with clustered SEs."""
    y = df[y_var]
    X = sm.add_constant(df[x_vars])
    try:
        from linearmodels.panel import PanelOLS as POLS
        mod = POLS(y, X, entity_effects=True)
        res = mod.fit(cov_type="clustered", cluster_entity=True)
    except ImportError:
        # Fallback: manual demeaning + clustered SEs via statsmodels
        print("  (linearmodels not installed; using manual demeaning approach)")
        # Demean within entity
        y_dm = y - y.groupby(level=0).transform("mean")
        X_dm = X.subtract(X.groupby(level=0).transform("mean"))
        X_dm["const"] = 1  # re-add constant
        model = sm.OLS(y_dm, X_dm)
        # Cluster at entity level
        groups = y.index.get_level_values(0)
        res = model.fit(cov_type="cluster", cov_kwds={"groups": groups})

    print(f"\n{'='*60}")
    print(f"  {label}")
    print(f"{'='*60}")
    print(res.summary)
    return res


# ══════════════════════════════════════════════════════════════════
# MODEL 1: Deficit ~ Year dummies + financial controls
# ══════════════════════════════════════════════════════════════════
model1_x = ["year_2020", "year_2021", "year_2022", "year_2023",
            "labor_ratio", "material_ratio", "subsidy_ratio",
            "debt_ratio", "log_revenue"]
res1 = run_fe("deficit", model1_x, "Model 1: Deficit ~ Year Dummies + Controls")

# ══════════════════════════════════════════════════════════════════
# MODEL 2: NI Margin ~ Year dummies + financial controls
# ══════════════════════════════════════════════════════════════════
model2_x = ["year_2020", "year_2021", "year_2022", "year_2023",
            "material_ratio", "subsidy_ratio"]
res2 = run_fe("ni_margin", model2_x, "Model 2: NI Margin ~ Year Dummies + Controls")

# ══════════════════════════════════════════════════════════════════
# MODEL 3: Deficit ~ Period dummies + financial controls
# ══════════════════════════════════════════════════════════════════
model3_x = ["covid_subsidy", "post_subsidy",
            "material_ratio", "subsidy_ratio", "labor_ratio",
            "debt_ratio", "log_revenue"]
res3 = run_fe("deficit", model3_x, "Model 3: Deficit ~ Period Dummies + Controls")

# ── Model 3 variant: without subsidy_ratio (mediation check) ──────
print("\n" + "=" * 60)
print("  Model 3 variant: WITHOUT subsidy_ratio (mediation check)")
print("=" * 60)
model3b_x = ["covid_subsidy", "post_subsidy",
             "material_ratio", "labor_ratio", "debt_ratio", "log_revenue"]
res3b = run_fe("deficit", model3b_x, "Model 3b: No subsidy_ratio")

# ══════════════════════════════════════════════════════════════════
# MODEL 4: Deficit ~ Period × Establishment type interactions
# ══════════════════════════════════════════════════════════════════
df["public_x_post"] = df["is_public"] * df["post_subsidy"]
df["univ_x_post"] = df["is_university"] * df["post_subsidy"]

model4_x = ["covid_subsidy", "post_subsidy",
            "public_x_post", "univ_x_post",
            "material_ratio", "subsidy_ratio"]
res4 = run_fe("deficit", model4_x, "Model 4: Deficit ~ Period × Establishment Interactions")

print("\nDone.")
