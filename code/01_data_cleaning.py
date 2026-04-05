#!/usr/bin/env python3
"""
01_data_cleaning.py
Load raw hospital financial data, fix known data quality issues,
construct balanced panel of tertiary and general hospitals (2019-2023).

Corresponds to: Paper §III-A (Data Source) and §III-B (Panel Construction)
"""

import pandas as pd
import numpy as np
import os

# ── Paths ──────────────────────────────────────────────────────────
RAW_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "hospital_financial_data.xlsx")
CLEAN_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "hospital_all_clean.pkl")

# ── Load ───────────────────────────────────────────────────────────
print("Loading raw data from:", RAW_PATH)
df = pd.read_excel(RAW_PATH, engine="openpyxl")
print(f"  Raw shape: {df.shape}")

# ── Fix known typos ────────────────────────────────────────────────
# "상급종병원" is a typo for "상급종합병원" (tertiary referral hospital)
if "종별" in df.columns:
    n_typo = (df["종별"] == "상급종병원").sum()
    df["종별"] = df["종별"].replace("상급종병원", "상급종합병원")
    print(f"  Fixed hospital type typo: {n_typo} rows (상급종병원 → 상급종합병원)")

# ── Remove duplicate hospital-year observations ────────────────────
# Known issue: 명지병원 has duplicate entries for 2021 and 2022
year_col = "회계연도"
id_col = "요양기관번호"
name_col = "요양기관명"

n_before = len(df)
df = df.drop_duplicates(subset=[id_col, year_col], keep="first")
n_after = len(df)
print(f"  Removed {n_before - n_after} duplicate hospital-year rows")

# ── Filter to tertiary and general hospitals ───────────────────────
HOSPITAL_TYPES = ["상급종합병원", "종합병원"]
df_filtered = df[df["종별"].isin(HOSPITAL_TYPES)].copy()
print(f"  After filtering to tertiary + general: {len(df_filtered)} rows")

# ── Filter to study period (2019-2023) ─────────────────────────────
YEARS = [2019, 2020, 2021, 2022, 2023]
df_filtered = df_filtered[df_filtered[year_col].isin(YEARS)].copy()
print(f"  After filtering to 2019-2023: {len(df_filtered)} rows")

# ── Construct balanced panel ───────────────────────────────────────
# Hospitals must report in ALL 5 years
hospital_year_counts = df_filtered.groupby(id_col)[year_col].nunique()
balanced_ids = hospital_year_counts[hospital_year_counts == len(YEARS)].index
df_panel = df_filtered[df_filtered[id_col].isin(balanced_ids)].copy()

n_hospitals = df_panel[id_col].nunique()
n_obs = len(df_panel)
print(f"\n  Balanced panel: {n_hospitals} hospitals × {len(YEARS)} years = {n_obs} observations")

# ── Count by type ──────────────────────────────────────────────────
type_counts = df_panel.drop_duplicates(subset=[id_col])["종별"].value_counts()
print("\n  Panel composition:")
for htype, count in type_counts.items():
    print(f"    {htype}: {count}")

estab_counts = df_panel.drop_duplicates(subset=[id_col])["설립형태"].value_counts()
print("\n  Establishment type:")
for etype, count in estab_counts.items():
    print(f"    {etype}: {count}")

# ── Convert numeric columns ────────────────────────────────────────
# Financial columns are often read as strings; convert to numeric
financial_cols = [c for c in df_panel.columns if c not in
                  [name_col, id_col, year_col, "결산월", "종별", "설립형태", "시도"]]
for col in financial_cols:
    df_panel[col] = pd.to_numeric(df_panel[col], errors="coerce")

# ── Save ───────────────────────────────────────────────────────────
df_panel.to_pickle(CLEAN_PATH)
print(f"\nSaved cleaned panel to: {CLEAN_PATH}")
print("Done.")
