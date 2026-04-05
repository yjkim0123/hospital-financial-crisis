# Hospital COVID-19 Financial Analysis

**Revenue Growth, Profit Collapse: The Post-Subsidy Financial Crisis in Korean Hospitals (2019–2023)**

Yongjun Kim & Eun Jung Sun

## Overview

This repository contains the analysis code for studying the financial impact of COVID-19 and subsequent subsidy withdrawal on 165 Korean hospitals (27 tertiary, 138 general) using a balanced panel of 825 hospital-year observations (2019–2023).

## Repository Structure

```
├── code/
│   ├── 01_data_cleaning.py        # Panel construction and data preparation
│   ├── 02_descriptive_analysis.py  # Descriptive statistics, deficit rates, cost decomposition
│   ├── 03_panel_fe.py              # Panel fixed effects regression (Models 1–4)
│   ├── 04_its_analysis.py          # Interrupted time series analysis (Models A–C)
│   ├── 05_subgroup_analysis.py     # Subgroup analysis by hospital/establishment type
│   ├── 06_ml_shap.py              # ML deficit prediction with SHAP (LR, RF, GBM)
│   ├── 07_ml_comparison.py        # Temporal validation, XGBoost, feature ablation, SHAP comparison
│   └── README.md                   # Code-specific documentation
├── data/
│   ├── hospital_financial_data.xlsx  # Raw KHIDI/HASPA financial disclosure data
│   ├── hospital_all.pkl             # Intermediate processed data
│   ├── hospital_all_clean.pkl       # Clean balanced panel (165 hospitals × 5 years)
│   ├── analysis_results.json        # Cached analysis results
│   └── ml_comparison_results.json   # ML comparison experiment results
├── paper/
│   ├── main_peerj.tex              # LaTeX manuscript
│   ├── refs.bib                    # BibTeX references
│   └── REVIEWER_SIMULATION_PEERJ.md
├── figures/
│   ├── fig_financial_trajectory.png
│   ├── fig_counterfactual.png
│   ├── fig_shap_bar.png
│   ├── fig_shap_summary.png
│   ├── fig_subgroup_deficit.png
│   ├── fig_ml_comparison.png
│   └── fig_shap_temporal.png
├── requirements.txt
└── README.md
```

## Run Order

Execute scripts in numerical order:

```bash
cd code/
python 01_data_cleaning.py        # → hospital_all_clean.pkl
python 02_descriptive_analysis.py  # → Tables 2–3, Figure 1–2
python 03_panel_fe.py              # → Table 4
python 04_its_analysis.py          # → Table 5
python 05_subgroup_analysis.py     # → Table 6, Figure 5
python 06_ml_shap.py              # → Table 7, Figures 3–4
python 07_ml_comparison.py        # → Tables 8–9, Figures 6–7
```

## Data

The hospital financial data are publicly available from the Korea Health Industry Development Institute (KHIDI) Hospital Financial Disclosure portal: https://haspa.khidi.or.kr

The dataset includes 236 financial line items per hospital-year covering:
- Balance sheet (assets, liabilities, equity)
- Income statement (medical revenue, medical costs by category, non-medical revenue/expenses)
- Hospital metadata (type, establishment type, bed count, location)

## Key Findings

- **Revenue-Cost Scissors**: Revenue grew 23.1% while costs grew 29.7% (2019–2023)
- **Deficit Rate**: Surged from 35.2% to 69.1%
- **Subsidy Masking**: 2021 deficit rate was 26.1% (actual) vs 83.6% (counterfactual)
- **Panel FE**: Post-subsidy period increased deficit probability by 13.6 pp (p=0.003)
- **ITS**: Post-subsidy increase of 28.9 pp (p<0.001)
- **ML Prediction**: Cross-validated AUC 0.857–0.860; Temporal AUC 0.780–0.809

## Requirements

```bash
pip install -r requirements.txt
```

Python 3.10+ required. See `requirements.txt` for package versions.

## License

This code is provided for academic research purposes. Please cite the paper if you use this code or methodology.

## Citation

Kim, Y., & Sun, E.J. (2026). Revenue Growth, Profit Collapse: The Post-Subsidy Financial Crisis in Korean Hospitals (2019–2023). *PeerJ Computer Science* (submitted).
