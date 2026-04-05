# CHECKLIST — IEEE Access Paper Final Review

**Paper:** "An Explainable Machine Learning Framework for Organizational Financial Distress Detection: Evidence from Korean Hospital Panel Data"  
**Authors:** Yongjun Kim, Eun Jung Sun (corresponding)  
**Date:** 2026-03-31

---

## 1. Title/Abstract Match Content
**Status: ✅ PASS**

The title accurately reflects the paper content: an explainable ML framework applied to organizational (hospital) financial distress detection using Korean data. The abstract faithfully summarizes all key components: framework design (4 stages), dataset (165 hospitals, 825 obs, 2019–2023), model results, SHAP findings, counterfactual analysis, and econometric validation.

---

## 2. All Tables/Figures Referenced in Text
**Status: ✅ PASS**

| Label | Type | Referenced in text? |
|-------|------|-------------------|
| `tab:panel_summary` | Table | ✅ Line 250 |
| `tab:financial_trajectory` | Table | ✅ Line 294 |
| `tab:cost_decomposition` | Table | ✅ Line 295 |
| `tab:features` | Table | ✅ Line 352 |
| `tab:ml_results` | Table | ✅ Line 469 |
| `tab:subsidy` | Table | ✅ Line 570 |
| `tab:subgroup` | Table | ✅ Line 617 |
| `tab:fe_results` | Table | ✅ Line 666 |
| `tab:its_results` | Table | ✅ Line 720 |
| `fig:shap_bar` | Figure | ✅ Line 523 |
| `fig:shap_summary` | Figure | ✅ Lines 523, 546 |
| `fig:counterfactual` | Figure | ✅ Line 570 |
| `fig:subgroup` | Figure | ✅ Line 617 |

All figures exist in `../figures/`: `fig_shap_bar.png`, `fig_shap_summary.png`, `fig_counterfactual.png`, `fig_subgroup_deficit.png` ✅

---

## 3. Numbers in Abstract Match Results
**Status: ⚠️ PARTIAL ISSUE**

| Claim (Abstract) | Body (Table/Text) | Match? |
|---|---|---|
| RF AUC 0.850 | Tab `ml_results`: RF = **0.850** | ✅ |
| GB AUC 0.843 | Tab `ml_results`: GB = **0.843** | ✅ |
| XGB AUC 0.840 | Tab `ml_results`: XGB = **0.840** | ✅ |
| LR AUC 0.776 | Tab `ml_results`: LR = **0.776** | ✅ |
| Temporal AUC 0.780 | Tab `ml_results`: GB temporal = **0.780** | ✅ |
| Material SHAP 0.777 | Text §V-B: **0.777** | ✅ |
| Labor SHAP 0.729 | Text §V-B: **0.729** | ✅ |
| 57.5 pp gap | Tab `tab:subsidy`: 2021 masking = **57.5** | ✅ |
| 28.9 pp (p<0.001) | Tab `tab:fe_results`: Model 3a Post-Subsidy = **+0.2894*** (p<0.001) | ✅ |

**⚠️ BUG FOUND (Line 507):** Text says "Random Forest (0.831) performs comparably" — this is WRONG. RF AUC is 0.850, not 0.831. This sentence seems like a leftover/typo. The preceding sentence already mentioned RF at 0.850. **This sentence appears to be a remnant that should either be deleted or corrected.** It currently creates a contradiction within the same paragraph.

---

## 4. DeLong Test Values
**Status: ✅ PASS (with minor redundancy issue)**

| Comparison | z | p | Matches? |
|---|---|---|---|
| XGB vs GB | -0.904 | 0.366 | ✅ (text line 509) |
| RF vs XGB | -2.507 | 0.012 | ✅ (text line 509) |
| RF vs GB | -2.178 | 0.029 | ✅ (text line 509) |
| Ensemble vs LR | p < 0.001 | — | ✅ (text line 509) |

**⚠️ Minor Issue:** Lines 509-510 have a duplicate/conflicting claim. Line 509 ends with "All three ensemble methods significantly outperform Logistic Regression ($p < 0.001$)." Line 510 says "However, all three ensemble methods significantly outperform Logistic Regression ($p < 0.01$)." The "However" makes no sense here—this is the same claim restated with a weaker threshold. One of these sentences should be deleted.

---

## 5. All \ref{} Resolve (No "??")
**Status: ✅ PASS**

All 38 `\label{}` definitions found. All `\ref{}` calls match existing labels. No "undefined reference" warnings in `main_access.log`. All section, table, figure, and equation references resolve correctly.

---

## 6. All Citations Exist in refs.bib
**Status: ✅ PASS**

32 unique citation keys used in tex. 34 entries in `refs.bib`. All cited keys have matching bib entries. 2 unused bib entries: `bai2023changes`, `fawcett2006introduction` — wait, `fawcett2006introduction` IS cited (line 425) and `bai2023changes` IS cited (line 88). All match.

---

## 7. Statistical Claims Have p-values
**Status: ✅ PASS**

| Claim | p-value provided? |
|---|---|
| McNemar test (2019 vs 2023) | ✅ p = 4.91×10⁻¹¹ |
| Wilcoxon signed-rank tests | ✅ p < 0.001 |
| DeLong tests (4 comparisons) | ✅ All p-values given |
| χ² test hospital type 2019 | ✅ p = 0.0004 |
| χ² test hospital type 2023 | ✅ p = 0.3265 |
| Kruskal-Wallis | ✅ p = 0.0002 |
| All FE regression coefficients | ✅ All p-values in table |
| All ITS coefficients | ✅ All p-values in table |
| Post-subsidy 28.9 pp | ✅ p < 0.001 |
| Subsidy ratio logistic regression | ✅ p = 0.002 |

---

## 8. Methodology Reproducible (Random Seeds, Library Versions)
**Status: ✅ PASS**

- Random seed: **42** (stated in §IV-D)
- Python: **3.10** (stated in §IV-C)
- scikit-learn: **1.3** (stated in §IV-C)
- XGBoost: **2.0** (stated in §IV-C)
- SHAP: **0.43** (stated in §IV-C)
- statsmodels: **0.14** (stated in §IV-C)
- Hyperparameters: all fixed at defaults, explicitly stated (no grid search)
- GitHub repo: `https://github.com/yjkim0123/hospital-financial-crisis`

---

## 9. Author Affiliations Correct
**Status: ✅ PASS**

- Kim → Department of Software, Ajou University, Suwon 16499 ✅
- Sun → Department of Accounting, College of Economics and Business Administration, Hannam University, Daejeon 34430 ✅
- Email addresses provided for both ✅
- Kim ORCID: 0000-0003-4234-4883 ✅

---

## 10. IEEE Access Format
**Status: ✅ PASS**

- `\documentclass{ieeeaccess}` ✅
- `ieeeaccess.cls` present in directory ✅
- `\EOD` before `\end{document}` ✅
- `\markboth{IEEE Access}{...}` ✅
- Required packages loaded (cite, amsmath, graphicx, textcomp, xcolor) ✅
- `\IEEEPARstart` used ✅
- `\IEEEkeywords` used ✅
- `IEEEbiography` blocks present ✅
- Author photos included ✅

---

## 11. COI + Funding Declarations Present
**Status: ✅ PASS**

- "Conflict of Interest" section: "The authors declare no conflict of interest." ✅
- "Funding" section: "This research received no external funding." ✅

---

## 12. Data Availability Statement
**Status: ✅ PASS**

"Data Availability Statement" section present with:
- KHIDI portal URL ✅
- GitHub repo URL ✅

---

## 13. No Hallucinated References
**Status: ⚠️ 1 SUSPICIOUS ENTRY**

Verified references against known publications:

| Key | Real? | Notes |
|---|---|---|
| altman1968financial | ✅ | Classic — J. Finance 1968 |
| ohlson1980financial | ✅ | Classic — JAR 1980 |
| breiman2001random | ✅ | Classic — Machine Learning 2001 |
| friedman2001greedy | ✅ | Classic — Annals of Statistics 2001 |
| chen2016xgboost | ✅ | KDD 2016 |
| lundberg2017unified | ✅ | NeurIPS 2017 |
| lundberg2020local | ✅ | Nature Machine Intelligence 2020 |
| barboza2017machine | ✅ | Expert Systems with Applications 2017 |
| zikeba2016ensemble | ✅ | Expert Systems with Applications 2016 |
| mai2019deep | ✅ | European J. Operational Research 2019 |
| moscatelli2020corporate | ✅ | Expert Systems with Applications 2020 |
| arrieta2020explainable | ✅ | Information Fusion 2020 |
| ribeiro2016why | ✅ | KDD 2016 (verified via ACM DL) |
| du2020techniques | ✅ | Communications of ACM 2020 |
| molnar2020interpretable | ✅ | ECML PKDD 2020 |
| doshi2017towards | ✅ | arXiv 2017 |
| shapley1953value | ✅ | Classic game theory |
| kaufman2016rising | ✅ | J. Rural Health 2016 |
| khullar2020covid | ✅ | JAMA 2020 |
| bai2023changes | ✅ | JAMA Health Forum 2023 |
| pedregosa2011scikit | ✅ | JMLR 2011 |
| hosmer2013applied | ✅ | Wiley textbook |
| hastie2009elements | ✅ | Springer textbook |
| wooldridge2010econometric | ✅ | MIT Press textbook |
| angrist2009mostly | ✅ | Princeton UP textbook |
| stone1974cross | ✅ | JRSS-B 1974 |
| rosenbaum1983central | ✅ | Biometrika 1983 |
| hanley1982meaning | ✅ | Radiology 1982 |
| fawcett2006introduction | ✅ | Pattern Recognition Letters 2006 |
| kornai1986soft | ✅ | Kyklos 1986 |
| delong1988comparing | ✅ | Biometrics 1988 |
| bernal2017interrupted | ✅ | Int J Epidemiology 2017 |
| hcfmupdates2023 | ⚠️ | Vague entry — lists "HIRA Policy Trend" but cites KHIDI in text. May not be a real citable publication in this form |
| **chen2023explainable** | **⚠️ SUSPICIOUS** | Claims "Explainable Machine Learning in Finance: A Review" in IEEE Access vol.11, pp.106556-106574, 2023, authored by "Huimin Chen and others." **Could not verify this exact paper.** Multiple XAI-in-finance reviews exist (in Finance Research Letters, AI Review, etc.) but this exact entry with these exact page numbers in IEEE Access could not be confirmed. The "and others" authorship is also unusually vague for a bib entry. |

**Action needed:** Verify `chen2023explainable` — search IEEE Access vol.11 for this exact paper. If it doesn't exist, replace with a verified XAI-in-finance review.

---

## 14. Tables Not Overflowing Columns
**Status: ⚠️ ISSUES DETECTED**

The compilation log shows **25 instances of `Overfull \hbox (505.12pt too wide)`** — these are the `table*` (double-column) tables being rendered. This is typical for `ieeeaccess.cls` with `table*` environments and usually renders correctly in the PDF. However:

- Single-column tables (`tab:panel_summary`, `tab:financial_trajectory`, `tab:cost_decomposition`, `tab:features`, `tab:ml_results`, `tab:subsidy`, `tab:subgroup`) use appropriate column widths
- Double-column tables (`tab:fe_results`, `tab:its_results`) use `table*` and `\footnotesize` — appropriate

**Minor concern:** The 505pt overfull warnings suggest the two-column tables may be slightly too wide. Verify in the PDF output.

---

## 15. Sun's ORCID — TODO Still There?
**Status: ❌ FAIL — TODO STILL PRESENT**

Line ~34 of main_access.tex:
```
% TODO: Add Sun's ORCID here if available (format: ORCID: 0000-000X-XXXX-XXXX)
```

**This TODO comment is still in the source.** While it's a LaTeX comment (won't appear in PDF), Sun's ORCID is still missing from the author block. IEEE Access strongly encourages ORCID for all authors. **Action: obtain Sun's ORCID and add it, or remove the TODO comment.**

---

## 🔴 CRITICAL ISSUES SUMMARY

| # | Issue | Severity | Action |
|---|---|---|---|
| 1 | **Line 507: "Random Forest (0.831)"** — wrong number, should be 0.850 or sentence deleted | 🔴 Critical | Fix immediately |
| 2 | **Lines 509-510: Duplicate LR comparison** — "p<0.001" then "However...p<0.01" | 🟡 Medium | Delete one sentence |
| 3 | **chen2023explainable** — cannot verify this IEEE Access paper exists | 🟡 Medium | Verify or replace |
| 4 | **Sun's ORCID TODO** still in source | 🟡 Medium | Add ORCID or remove TODO |
| 5 | **hcfmupdates2023** — vague/institutional reference | 🟢 Low | Consider improving citation |
| 6 | **Table overflow warnings** — verify PDF rendering | 🟢 Low | Check PDF visually |

---

## ✅ PASSING ITEMS

- Title/abstract consistency ✅
- All tables/figures referenced ✅
- Key numbers match (except line 507 bug) ✅
- DeLong values correct ✅
- All \ref{} resolve ✅
- Citations match bib entries ✅
- Statistical claims have p-values ✅
- Reproducibility info complete ✅
- Author affiliations correct ✅
- IEEE Access format correct ✅
- COI + Funding present ✅
- Data availability present ✅
- AI declaration present ✅
- Author contributions present ✅
