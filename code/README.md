# Analysis Code for Korean Hospital Financial Crisis Study

## Overview
This directory contains Python scripts that reproduce the analyses reported in the paper
"Revenue Growth, Profit Collapse: The Post-Subsidy Financial Crisis in Korean Hospitals (2019–2023)."

## Requirements
```
Python >= 3.10
pandas >= 2.0
numpy >= 1.24
scipy >= 1.10
statsmodels >= 0.14
scikit-learn >= 1.3
shap >= 0.42
matplotlib >= 3.7
seaborn >= 0.12
openpyxl >= 3.1  # for xlsx reading
```

Install via:
```bash
pip install pandas numpy scipy statsmodels scikit-learn shap matplotlib seaborn openpyxl
```

## Data
- **Raw data**: `../data/hospital_financial_data.xlsx` (from KHIDI/HASPA portal)
- **Cleaned data**: `../data/hospital_all_clean.pkl` (output of step 01)

## Scripts (Run in Order)

| Script | Description | Corresponds to |
|--------|-------------|----------------|
| `01_data_cleaning.py` | Load raw Excel, fix typos, remove duplicates, create balanced panel | §III-A,B |
| `02_descriptive_analysis.py` | Deficit rates, cost decomposition, counterfactual analysis | §IV-A, §IV-B (Experiments 1–2) |
| `03_panel_fe.py` | Panel fixed effects regression (Models 1–4) | §IV-C (Experiment 3) |
| `04_its_analysis.py` | Interrupted time series (Models A–C) | §IV-D (Experiment 4) |
| `05_subgroup_analysis.py` | Subgroup analysis by hospital type and establishment type | §IV-E (Experiment 5) |
| `06_ml_shap.py` | ML models (LR, RF, GBM) with 5-fold CV and SHAP | §IV-F (Experiment 6) |

```bash
cd code/
python 01_data_cleaning.py
python 02_descriptive_analysis.py
python 03_panel_fe.py
python 04_its_analysis.py
python 05_subgroup_analysis.py
python 06_ml_shap.py
```

## Output
- Figures are saved to `../figures/`
- Numerical results are printed to stdout

## Notes
- The balanced panel requires hospitals reporting continuously for 2019–2023
- Random seed is 42 throughout for reproducibility
- All monetary values are in KRW (Korean Won)
