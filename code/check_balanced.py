"""
Check if hospital 33100225 is in the balanced panel used by the COVID paper.
The COVID paper uses 165 hospitals × 5 years (2019-2023) = 825 obs.
"""
import pandas as pd

BASE = '/Users/yongjun_kim/Documents/project_hospital'
df = pd.read_pickle(f'{BASE}/data/hospital_all_clean.pkl')

# Check if hospital 33100225 appears in all years 2019-2023
target = df[df['요양기관번호'] == '33100225']
print("Hospital 33100225 appearances:")
print(target[['요양기관번호', '회계연도', '종별', '설립형태']].to_string())

# Simulate balanced panel creation
years_needed = [2019, 2020, 2021, 2022, 2023]

# First dedup
df_dedup = df.drop_duplicates(subset=['요양기관번호', '회계연도'], keep='first')
print(f"\nAfter dedup: {len(df_dedup)} rows (from {len(df)})")

# Find hospitals appearing in all 5 years
hospital_year_counts = df_dedup[df_dedup['회계연도'].isin(years_needed)].groupby('요양기관번호')['회계연도'].nunique()
balanced_hospitals = hospital_year_counts[hospital_year_counts == 5].index
print(f"Hospitals in all 5 years (deduped): {len(balanced_hospitals)}")

# Without dedup
hospital_year_counts_raw = df[df['회계연도'].isin(years_needed)].groupby('요양기관번호')['회계연도'].nunique()
balanced_hospitals_raw = hospital_year_counts_raw[hospital_year_counts_raw == 5].index
print(f"Hospitals in all 5 years (raw): {len(balanced_hospitals_raw)}")

# Check if 33100225 is in balanced panel
print(f"\n33100225 in balanced panel (deduped): {'33100225' in balanced_hospitals}")
print(f"33100225 in balanced panel (raw): {'33100225' in balanced_hospitals_raw}")

# Create balanced panel and check for dupes
balanced_raw = df[df['요양기관번호'].isin(balanced_hospitals_raw) & df['회계연도'].isin(years_needed)]
print(f"\nBalanced panel (raw): {len(balanced_raw)} rows")
dupes_in_balanced = balanced_raw.duplicated(subset=['요양기관번호', '회계연도']).sum()
print(f"Duplicates in balanced panel: {dupes_in_balanced}")
if dupes_in_balanced > 0:
    print("🔴 Balanced panel has duplicates!")
    dup_records = balanced_raw[balanced_raw.duplicated(subset=['요양기관번호', '회계연도'], keep=False)]
    print(dup_records[['요양기관번호', '회계연도', '종별']].to_string())
else:
    print("✅ Balanced panel is clean")

# Check paper's stated numbers
print(f"\nPaper says: 165 hospitals × 5 years = 825 obs")
print(f"Actual balanced (raw): {len(balanced_hospitals_raw)} hospitals × 5 = {len(balanced_hospitals_raw)*5}")
print(f"Actual balanced (deduped): {len(balanced_hospitals)} hospitals × 5 = {len(balanced_hospitals)*5}")
