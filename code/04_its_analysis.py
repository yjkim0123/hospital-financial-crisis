#!/usr/bin/env python3
"""
04_its_analysis.py
Interrupted time series analysis (Models A-C).

Corresponds to: Paper §IV-D (Experiment 4)
"""

import pandas as pd
import numpy as np
import statsmodels.api as sm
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

for col in [MED_REV, MED_COST, LABOR, MATERIAL, ADMIN, NET_INCOME,
            DONATION, TOTAL_ASSETS, TOTAL_LIAB, NON_MED_REV]:
    df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

# ── Filter to balanced panel ───────────────────────────────────────
YEARS = [2019, 2020, 2021, 2022, 2023]
HOSPITAL_TYPES = ["상급종합병원", "종합병원"]
df = df[df["종별"].isin(HOSPITAL_TYPES) & df[YEAR].isin(YEARS)]
panel_ids = df.groupby(ID)[YEAR].nunique()
panel_ids = panel_ids[panel_ids == 5].index
df = df[df[ID].isin(panel_ids)].copy()

# ── Construct variables ────────────────────────────────────────────
df["deficit"] = (df[NET_INCOME] < 0).astype(int)
df["labor_ratio"] = df[LABOR] / df[MED_REV].replace(0, np.nan)
df["material_ratio"] = df[MATERIAL] / df[MED_REV].replace(0, np.nan)
df["total_revenue"] = df[MED_REV] + df[NON_MED_REV].clip(lower=0)
df["subsidy_ratio"] = df[DONATION] / df["total_revenue"].replace(0, np.nan)
df["debt_ratio"] = df[TOTAL_LIAB] / df[TOTAL_ASSETS].replace(0, np.nan)
df["log_revenue"] = np.log(df[MED_REV].clip(lower=1))

# ITS variables
df["time"] = df[YEAR] - 2019  # 0, 1, 2, 3, 4
df["covid_sub"] = df[YEAR].isin([2020, 2021, 2022]).astype(int)
df["post_sub"] = (df[YEAR] == 2023).astype(int)

# For Model C: trend + level shift
df["post_indicator"] = (df[YEAR] >= 2023).astype(int)
df["post_level"] = df["post_indicator"]
df["time_x_post"] = df["time"] * df["post_indicator"]

df = df.set_index([ID, YEAR])
df = df.dropna(subset=["deficit", "material_ratio", "subsidy_ratio",
                        "labor_ratio", "debt_ratio", "log_revenue"])

N = df.index.get_level_values(0).nunique()
print(f"Panel: {N} hospitals, {len(df)} observations\n")


# ══════════════════════════════════════════════════════════════════
def run_fe(y_var, x_vars, label=""):
    """Entity FE with clustered SEs."""
    y = df[y_var]
    X = sm.add_constant(df[x_vars])
    try:
        from linearmodels.panel import PanelOLS as POLS
        mod = POLS(y, X, entity_effects=True)
        res = mod.fit(cov_type="clustered", cluster_entity=True)
    except ImportError:
        y_dm = y - y.groupby(level=0).transform("mean")
        X_dm = X.subtract(X.groupby(level=0).transform("mean"))
        X_dm["const"] = 1
        model = sm.OLS(y_dm, X_dm)
        groups = y.index.get_level_values(0)
        res = model.fit(cov_type="cluster", cov_kwds={"groups": groups})

    print(f"\n{'='*60}")
    print(f"  {label}")
    print(f"{'='*60}")
    print(res.summary)
    return res


# ══════════════════════════════════════════════════════════════════
# ITS Model A: Deficit ~ Period (no controls)
# ══════════════════════════════════════════════════════════════════
its_a_x = ["time", "covid_sub", "post_sub"]
res_a = run_fe("deficit", its_a_x, "ITS Model A: Deficit ~ Period (no controls)")

# ══════════════════════════════════════════════════════════════════
# ITS Model B: Deficit ~ Period + Financial Controls
# ══════════════════════════════════════════════════════════════════
its_b_x = ["time", "covid_sub", "post_sub",
           "material_ratio", "subsidy_ratio", "labor_ratio",
           "debt_ratio", "log_revenue"]
res_b = run_fe("deficit", its_b_x, "ITS Model B: Deficit ~ Period + Controls")

# ══════════════════════════════════════════════════════════════════
# ITS Model C: Trend + Level Shift
# ══════════════════════════════════════════════════════════════════
its_c_x = ["time", "post_level", "time_x_post"]
res_c = run_fe("deficit", its_c_x, "ITS Model C: Trend + Level Shift")

print("\nDone.")
