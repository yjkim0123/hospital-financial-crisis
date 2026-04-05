"""
Check for duplicate records in hospital (COVID) project data.
"""
import pandas as pd

BASE = '/Users/yongjun_kim/Documents/project_hospital'

for fname in ['hospital_all.pkl', 'hospital_all_clean.pkl']:
    print(f"\n{'='*60}")
    print(f"FILE: {fname}")
    print(f"{'='*60}")
    try:
        df = pd.read_pickle(f'{BASE}/data/{fname}')
        print(f"Shape: {df.shape}")
        print(f"Columns: {list(df.columns[:10])}...")
        
        # Try common ID columns
        for id_col in ['요양기관번호', 'hospital_id', 'id', '기관번호']:
            if id_col in df.columns:
                print(f"\nID column: {id_col}")
                break
        else:
            id_col = None
            print("No obvious ID column found")
            print(f"All columns: {list(df.columns)}")
        
        # Check year column
        for yr_col in ['회계연도', 'year', '연도']:
            if yr_col in df.columns:
                print(f"Year column: {yr_col}")
                years = sorted(df[yr_col].unique())
                print(f"Years: {years}")
                break
        else:
            yr_col = None
            print("No obvious year column found")
        
        if id_col and yr_col:
            # Check duplicates per year
            total_dupes = 0
            for y in sorted(df[yr_col].unique()):
                subset = df[df[yr_col] == y]
                n_total = len(subset)
                n_unique = subset[id_col].nunique()
                if n_total != n_unique:
                    dupes = n_total - n_unique
                    total_dupes += dupes
                    print(f"  Year {y}: {n_total} records, {n_unique} unique → {dupes} DUPLICATES!")
                    dup_ids = subset[subset.duplicated(subset=id_col, keep=False)][id_col].unique()
                    for did in dup_ids[:5]:
                        cnt = len(subset[subset[id_col] == did])
                        print(f"    Hospital {did}: {cnt} records")
                else:
                    print(f"  Year {y}: {n_total} records, all unique ✅")
            
            # Overall duplicate check
            overall_dupes = df.duplicated(subset=[id_col, yr_col]).sum()
            print(f"\nOverall duplicates (id+year): {overall_dupes}")
            if total_dupes == 0:
                print("✅ No duplicates found!")
            else:
                print(f"🔴 Total duplicates across years: {total_dupes}")
    except Exception as e:
        print(f"Error: {e}")
