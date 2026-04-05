#!/usr/bin/env python3
"""
02_descriptive_analysis.py
Compute deficit rates by year, cost decomposition, counterfactual analysis.

Corresponds to: Paper §IV-A (Experiment 1) and §IV-B (Experiment 2)
"""

import pandas as pd
import numpy as np
from scipy import stats
import os

# ── Paths & Load ───────────────────────────────────────────────────
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "hospital_all_clean.pkl")
df = pd.read_pickle(DATA_PATH)

# ── Column references (Korean accounting labels) ──────────────────
YEAR = "회계연도"
ID = "요양기관번호"
MED_REV = "Ⅰ.의료수익"
MED_COST = "Ⅱ.의료비용"
LABOR = "    1.인건비"
MATERIAL = "    2.재료비"
ADMIN = "    3.관리운영비"
NET_INCOME = "    당기순이익(순손실)"
DONATION = "    13.기부금수익"

# Ensure numeric
for col in [MED_REV, MED_COST, LABOR, MATERIAL, ADMIN, NET_INCOME, DONATION]:
    df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

# ── Filter to balanced panel (2019-2023) ───────────────────────────
YEARS = [2019, 2020, 2021, 2022, 2023]
HOSPITAL_TYPES = ["상급종합병원", "종합병원"]
df = df[df["종별"].isin(HOSPITAL_TYPES) & df[YEAR].isin(YEARS)]
panel_ids = df.groupby(ID)[YEAR].nunique()
panel_ids = panel_ids[panel_ids == 5].index
df = df[df[ID].isin(panel_ids)].copy()

N = df[ID].nunique()
print(f"Panel: {N} hospitals, {len(df)} observations\n")

# ── Deficit indicator ──────────────────────────────────────────────
df["deficit"] = (df[NET_INCOME] < 0).astype(int)

# ══════════════════════════════════════════════════════════════════
# EXPERIMENT 1: Descriptive Financial Analysis
# ══════════════════════════════════════════════════════════════════
print("=" * 60)
print("EXPERIMENT 1: Deficit Rate Trajectory")
print("=" * 60)

for year in YEARS:
    sub = df[df[YEAR] == year]
    rate = sub["deficit"].mean() * 100
    mean_rev = sub[MED_REV].mean() / 1e8  # in 억 KRW
    mean_cost = sub[MED_COST].mean() / 1e8
    margin = ((sub[MED_REV] - sub[MED_COST]) / sub[MED_REV]).mean() * 100
    print(f"  {year}: Deficit rate = {rate:.1f}%, "
          f"Mean rev = {mean_rev:,.0f}억, Mean cost = {mean_cost:,.0f}억, "
          f"Margin = {margin:+.2f}%")

# ── McNemar test (2019 vs 2023) ────────────────────────────────────
d2019 = df[df[YEAR] == 2019].set_index(ID)["deficit"]
d2023 = df[df[YEAR] == 2023].set_index(ID)["deficit"]
common = d2019.index.intersection(d2023.index)
a = ((d2019.loc[common] == 0) & (d2023.loc[common] == 0)).sum()  # surplus->surplus
b = ((d2019.loc[common] == 0) & (d2023.loc[common] == 1)).sum()  # surplus->deficit
c = ((d2019.loc[common] == 1) & (d2023.loc[common] == 0)).sum()  # deficit->surplus
d = ((d2019.loc[common] == 1) & (d2023.loc[common] == 1)).sum()  # deficit->deficit
chi2 = (b - c) ** 2 / (b + c) if (b + c) > 0 else 0
p_mcnemar = stats.chi2.sf(chi2, df=1)
print(f"\n  McNemar test (2019 vs 2023): chi2={chi2:.2f}, p={p_mcnemar:.2e}")
print(f"    Newly deficit (surplus→deficit): {b}")
print(f"    Recovered (deficit→surplus): {c}")

# ── Revenue-Cost Scissors ──────────────────────────────────────────
print("\n  Revenue-Cost Scissors (2019→2023):")
rev_2019 = df[df[YEAR] == 2019][MED_REV].sum()
rev_2023 = df[df[YEAR] == 2023][MED_REV].sum()
cost_2019 = df[df[YEAR] == 2019][MED_COST].sum()
cost_2023 = df[df[YEAR] == 2023][MED_COST].sum()
print(f"    Revenue growth: {(rev_2023/rev_2019 - 1)*100:.1f}%")
print(f"    Cost growth: {(cost_2023/cost_2019 - 1)*100:.1f}%")

# ── Cost Decomposition ─────────────────────────────────────────────
print("\n  Cost Decomposition (aggregate 2019→2023):")
for label, col in [("Labor", LABOR), ("Material", MATERIAL), ("Admin", ADMIN)]:
    inc = df[df[YEAR] == 2023][col].sum() - df[df[YEAR] == 2019][col].sum()
    total_inc = cost_2023 - cost_2019
    share = inc / total_inc * 100
    print(f"    {label}: {inc/1e12:.3f} 조 KRW ({share:.1f}%)")
print(f"    Total: {(cost_2023 - cost_2019)/1e12:.3f} 조 KRW")

# ── Paired median growth rates ─────────────────────────────────────
print("\n  Paired median growth rates (2019→2023):")
pivot_rev = df.pivot_table(values=MED_REV, index=ID, columns=YEAR)
pivot_cost = df.pivot_table(values=MED_COST, index=ID, columns=YEAR)
pivot_labor = df.pivot_table(values=LABOR, index=ID, columns=YEAR)
rev_growth = ((pivot_rev[2023] / pivot_rev[2019]) - 1) * 100
cost_growth = ((pivot_cost[2023] / pivot_cost[2019]) - 1) * 100
labor_growth = ((pivot_labor[2023] / pivot_labor[2019]) - 1) * 100
print(f"    Revenue: +{rev_growth.median():.1f}%")
print(f"    Cost: +{cost_growth.median():.1f}%")
print(f"    Labor: +{labor_growth.median():.1f}%")

# ── Wilcoxon signed-rank tests ─────────────────────────────────────
print("\n  Wilcoxon signed-rank tests (2019 vs 2023):")
for label, col in [("Revenue", MED_REV), ("Cost", MED_COST), ("Labor", LABOR)]:
    v2019 = df[df[YEAR] == 2019].set_index(ID)[col]
    v2023 = df[df[YEAR] == 2023].set_index(ID)[col]
    common = v2019.index.intersection(v2023.index)
    stat, p = stats.wilcoxon(v2023.loc[common], v2019.loc[common])
    print(f"    {label}: W={stat:.0f}, p={p:.2e}")


# ══════════════════════════════════════════════════════════════════
# EXPERIMENT 2: Counterfactual (Subsidy Masking Effect)
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 60)
print("EXPERIMENT 2: Counterfactual Analysis")
print("=" * 60)

# Baseline donation revenue (2019) per hospital
baseline_donation = df[df[YEAR] == 2019].set_index(ID)[DONATION]

# Aggregate subsidy stats
print("\n  Aggregate donation revenue by year (조 KRW):")
for year in YEARS:
    total = df[df[YEAR] == year][DONATION].sum() / 1e12
    print(f"    {year}: {total:.3f}")

# Counterfactual: replace donation revenue with 2019 level
print("\n  Actual vs Counterfactual deficit rates:")
for year in YEARS:
    sub = df[df[YEAR] == year].set_index(ID).copy()
    actual_rate = sub["deficit"].mean() * 100

    if year == 2019:
        cf_rate = actual_rate
    else:
        # Counterfactual NI = NI - (Donation_t - Donation_2019)
        donation_diff = sub[DONATION] - baseline_donation.reindex(sub.index).fillna(0)
        cf_ni = sub[NET_INCOME] - donation_diff
        cf_deficit_rate = (cf_ni < 0).mean() * 100
        cf_rate = cf_deficit_rate

    mask_pp = cf_rate - actual_rate if year != 2019 else 0
    print(f"    {year}: Actual={actual_rate:.1f}%, "
          f"Counterfactual={cf_rate:.1f}%, "
          f"Masking={mask_pp:.1f} pp")

print("\nDone.")
