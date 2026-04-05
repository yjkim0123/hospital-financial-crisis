#!/usr/bin/env python3
"""
05_subgroup_analysis.py
Subgroup analysis by hospital type and establishment type.

Corresponds to: Paper §IV-E (Experiment 5)
"""

import pandas as pd
import numpy as np
from scipy import stats
import os

# ── Paths & Load ───────────────────────────────────────────────────
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "hospital_all_clean.pkl")
df = pd.read_pickle(DATA_PATH)

# ── Column references ──────────────────────────────────────────────
YEAR = "회계연도"
ID = "요양기관번호"
NET_INCOME = "    당기순이익(순손실)"
HTYPE = "종별"
ETYPE = "설립형태"

df[NET_INCOME] = pd.to_numeric(df[NET_INCOME], errors="coerce").fillna(0)

# ── Filter to balanced panel (2019-2023) ───────────────────────────
YEARS = [2019, 2020, 2021, 2022, 2023]
HOSPITAL_TYPES = ["상급종합병원", "종합병원"]
df = df[df[HTYPE].isin(HOSPITAL_TYPES) & df[YEAR].isin(YEARS)]
panel_ids = df.groupby(ID)[YEAR].nunique()
panel_ids = panel_ids[panel_ids == 5].index
df = df[df[ID].isin(panel_ids)].copy()

df["deficit"] = (df[NET_INCOME] < 0).astype(int)

N = df[ID].nunique()
print(f"Panel: {N} hospitals, {len(df)} observations\n")


# ══════════════════════════════════════════════════════════════════
# Hospital Type Analysis (Tertiary vs General)
# ══════════════════════════════════════════════════════════════════
print("=" * 60)
print("Hospital Type Analysis")
print("=" * 60)

for year in YEARS:
    sub = df[df[YEAR] == year]
    print(f"\n  {year}:")
    for htype in HOSPITAL_TYPES:
        hsub = sub[sub[HTYPE] == htype]
        rate = hsub["deficit"].mean() * 100
        n = len(hsub)
        print(f"    {htype} (n={n}): {rate:.1f}%")

    # Chi-square test
    ct = pd.crosstab(sub[HTYPE], sub["deficit"])
    if ct.shape == (2, 2):
        chi2, p, dof, expected = stats.chi2_contingency(ct)
        print(f"    χ² test: chi2={chi2:.4f}, p={p:.4f}")


# ══════════════════════════════════════════════════════════════════
# Establishment Type Analysis
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 60)
print("Establishment Type Analysis")
print("=" * 60)

# Map to paper categories
ESTAB_MAP = {
    "의료법인": "Medical corporation",
    "공립": "Public",
    "학교법인": "University",
}
ESTAB_TYPES = ["의료법인", "공립", "학교법인"]

for year in YEARS:
    sub = df[df[YEAR] == year]
    print(f"\n  {year}:")
    for etype in ESTAB_TYPES:
        esub = sub[sub[ETYPE] == etype]
        if len(esub) > 0:
            rate = esub["deficit"].mean() * 100
            n = len(esub)
            label = ESTAB_MAP.get(etype, etype)
            print(f"    {label} (n={n}): {rate:.1f}%")


# ══════════════════════════════════════════════════════════════════
# Kruskal-Wallis test: NI change by establishment type
# ══════════════════════════════════════════════════════════════════
print("\n" + "=" * 60)
print("Kruskal-Wallis Test: Net Income Change (2019→2023) by Establishment Type")
print("=" * 60)

ni_2019 = df[df[YEAR] == 2019].set_index(ID)[NET_INCOME]
ni_2023 = df[df[YEAR] == 2023].set_index(ID)[NET_INCOME]
estab_2019 = df[df[YEAR] == 2019].set_index(ID)[ETYPE]

delta_ni = (ni_2023 - ni_2019).dropna()
delta_ni = delta_ni[delta_ni.index.isin(estab_2019.index)]

groups = []
labels = []
for etype in ESTAB_TYPES:
    ids = estab_2019[estab_2019 == etype].index
    vals = delta_ni[delta_ni.index.isin(ids)]
    groups.append(vals.values)
    median_val = vals.median() / 1e8  # in 억 KRW
    label = ESTAB_MAP.get(etype, etype)
    labels.append(label)
    print(f"  {label}: median ΔNI = {median_val:+.1f} 억 KRW (n={len(vals)})")

H, p = stats.kruskal(*groups)
print(f"\n  Kruskal-Wallis H = {H:.2f}, p = {p:.4f}")

print("\nDone.")
