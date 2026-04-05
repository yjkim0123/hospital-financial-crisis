# Detailed Academic Review: main_peerj.tex

**Paper:** "Revenue Growth, Profit Collapse: The Post-Subsidy Financial Crisis in Korean Hospitals (2019–2023)"
**Target Journal:** PeerJ (IF 2.7)
**Reviewer Date:** 2026-03-02
**Review Type:** Pre-submission internal review (strict)

---

## Executive Summary

The paper presents a well-structured, data-rich analysis of the post-COVID financial crisis in Korean hospitals using a balanced panel of 165 hospitals over 2019–2023. The methodology is generally sound, combining descriptive analysis, panel fixed effects, interrupted time series, and machine learning. The writing is clear and the narrative is compelling. However, I have identified **one critical reference fabrication**, several major issues regarding internal consistency and methodological interpretation, and numerous minor issues that should be addressed before submission.

**Overall Recommendation: FIX THEN SUBMIT**

The paper has strong potential for PeerJ but requires corrections to the critical reference error, resolution of a significant internal inconsistency between the ITS interpretation and subsidy masking findings, and several minor fixes detailed below.

---

## CRITICAL Issues

### C1. Fabricated Reference: `bai2023changes` — WRONG AUTHORS AND PAGE NUMBER

**This is the most serious issue in the manuscript.**

The bib entry for `bai2023changes` reads:
```
Bai, Ge and Patel, Atul and Engel, Jonathan and Gee, Rebekah E. and Zare, Hossein
"Changes in US Hospital Financial Performance During the COVID-19 Public Health Emergency"
JAMA Health Forum, 4(7), e232195, 2023
```

**The actual paper with this exact title** is:
```
Gidwani, Risha and Damberg, Cheryl L.
"Changes in US Hospital Financial Performance During the COVID-19 Public Health Emergency"
JAMA Health Forum, 4(7), e231928, 2023
PMID: 37450295
```

The bib entry has the **wrong authors** (Bai, Ge et al. instead of Gidwani & Damberg) and the **wrong article ID** (e232195 instead of e231928). While Ge Bai does publish in JAMA Health Forum (e.g., Wang, Bai & Anderson, 2022: "COVID-19 and Hospital Financial Viability in the US"), she is not an author on this particular paper.

This pattern — real title + real journal + real year/volume + fabricated author list and page number — is a hallmark of **AI-generated reference hallucination**. This must be corrected before submission.

**Fix:** Replace the entire bib entry with the correct authors (Gidwani R, Damberg CL), correct article ID (e231928), and verify the DOI: `10.1001/jamahealthforum.2023.1928`. Update all in-text citations accordingly. Consider whether the paper's claims about this reference still hold with the correct source.

---

## MAJOR Issues

### M1. Internal Inconsistency: ITS "Pre-Existing Improving Trend" vs. Subsidy Masking

The ITS Model C reports a "pre-existing time trend" of −0.0370 (p = 0.007), interpreted as hospitals were "on an improving path" before the post-subsidy shock. The paper then claims: "the post-subsidy shock overwhelmed nearly twelve years' worth of pre-existing improvement."

**Problem:** This interpretation directly contradicts the paper's own central finding from Experiment 2 (Subsidy Masking). The "pre-intervention period" for Model C's ITS is 2019–2022. The deficit rates during this period are:
- 2019: 35.2%, 2020: 46.7%, 2021: 26.1%, 2022: 29.7%

The downward trend in this period is **driven by subsidy infusion** in 2021–2022 (the paper itself shows the counterfactual rate was 81–84% in those years). The ITS time coefficient captures a subsidy-driven apparent improvement, not a genuine structural improvement.

The paper cannot simultaneously argue that:
1. The 2021 recovery was "entirely an artifact of government transfers" (Experiment 2)
2. The pre-2023 trend represents genuine "pre-existing improvement" (ITS Model C)

**Fix:** Reframe the ITS trend interpretation. The negative time coefficient reflects the *observed* trajectory (driven by subsidies), not an underlying improvement. Discuss this explicitly as the "apparent improving trend" and note that it is itself partly a manifestation of the subsidy masking effect. The level shift finding (+0.4394) remains valid and important — it simply needs to be interpreted against a subsidy-inflated baseline rather than a "genuine improvement" baseline.

### M2. Author Contributions: "Funding Acquisition" Contradicts Funding Statement

The Author Contributions section lists Eun Jung Sun's roles as including "Funding acquisition." However, the Funding section explicitly states: *"This research received no specific grant from any funding agency in the public, commercial, or not-for-profit sectors."*

This is a direct contradiction that PeerJ editorial staff will flag.

**Fix:** Either (a) remove "Funding acquisition" from Eun Jung Sun's contributions, or (b) if there was institutional/departmental support not captured in the Funding statement, update the Funding section accordingly.

### M3. Equation 4 vs. Table 6 Model C Discrepancy

Equation 4 (the extended ITS specification) includes three coefficients:
- β₁ (time)
- β₂ (post_level)
- β₃ (time × post)

However, Table 6 Model C only reports two of these (time and post_level). The interaction term β₃ is absent from the results. With only one post-intervention year (2023), `post_level` and `time × post` may be collinear (post_level = 1 only when time = 4, making time×post = 4×post_level). If the interaction was dropped due to collinearity, this should be stated. If estimated, results should be reported.

**Fix:** Either (a) report the interaction term, or (b) if dropped, revise Equation 4 to match the actual estimated model and explain why.

### M4. Cost Decomposition Arithmetic Error

Table 3 reports:
- Labor costs: 3.259 trillion KRW
- Material costs: 2.365 trillion KRW
- Administrative costs: 1.147 trillion KRW
- **Total: 6.773 trillion KRW**

But 3.259 + 2.365 + 1.147 = **6.771**, not 6.773. The discrepancy is 0.002 trillion KRW (2 billion KRW). Similarly, the percentage shares (48.1 + 34.9 + 16.9 = 99.9%) do not sum to 100%.

While this is likely a rounding issue, in a paper about financial data, arithmetic that doesn't add up undermines credibility.

**Fix:** Either adjust the component values so they sum exactly to the stated total, or add a note that minor rounding differences exist.

### M5. Missing R² and Performance Metrics in Tables

- **Table 5 (FE results):** R² within is "—" for Models 3 and 4. These should be reported.
- **Table 6 (ITS results):** R² within is "—" for Model C.
- **Table 7 (ML results):** Accuracy is "—" for Logistic Regression. All metrics should be reported for all models to enable fair comparison.

**Fix:** Report all available metrics. If a metric is genuinely unavailable, explain why.

---

## MINOR Issues

### m1. XGBoost Citation for scikit-learn Implementation
The Methods section cites Gradient Boosting as `\citep{friedman2001greedy, chen2016xgboost}`, but the implementation uses scikit-learn's `GradientBoostingClassifier`, not XGBoost. Chen & Guestrin (2016) describes XGBoost specifically. The correct citation for the scikit-learn implementation is Friedman (2001) alone, or add a note that the cite is for the general gradient boosting family.

### m2. "Revenue–Cost Scissors" Terminology
The paper introduces this term as a novel concept but presents it as if it were established terminology. If it is original to this paper, state so explicitly (e.g., "a pattern we term the revenue–cost scissors effect"). If borrowed, cite the source. The current treatment in the Discussion ("Our findings reveal a structural mechanism we term the revenue–cost scissors") is only in the Discussion — the term is used without attribution earlier in the Introduction and Results.

### m3. "Convergence" Language for FE vs. ITS
The text states: "The convergence between the fixed effects regression (Model 3: +0.1361) and the ITS (Model B: +0.2894) reinforces the robustness of the post-subsidy effect." However, these coefficients differ by more than a factor of two (0.1361 vs. 0.2894). While the paper explains this difference in the next sentence, calling a 2× difference "convergence" may overstate agreement. Consider using "consistency in direction and significance" instead.

### m4. No Ethics/IRB Statement
PeerJ requires an ethics statement. Although this study uses publicly available institutional financial data (not human subjects), PeerJ expects authors to explicitly state that IRB/ethics review was not required and why. Add a brief statement such as: *"This study uses publicly available institutional financial data and does not involve human participants, specimens, or personal data. Institutional ethics review was not required."*

### m5. Eun Jung Sun Affiliation — Overly Specific?
The specified affiliation is: "Dept. of Accounting, Hannam University, Daejeon 34430." The manuscript lists: "Department of Accounting, **College of Economics and Business Administration**, Hannam University, Daejeon 34430." The inclusion of the College-level organizational unit is more specific. This is not wrong per se, but verify that PeerJ allows this level of nesting and that it matches the preferred institutional format.

### m6. Table 2 Sparse Data
Table 2 (Financial Trajectory) has many "—" entries for 2020–2022 (revenue, cost, margin, etc.). While the paper focuses on 2019 vs. 2023 comparisons, presenting a mostly empty 5-column table may invite reviewer questions. Consider either (a) filling in the intermediate years' data, or (b) restructuring as a 2-column table (2019 vs. 2023) which would be tighter.

### m7. Table 4 (Subsidy) Sparse Data
Similarly, donation revenue is only shown for 2021 and 2023 (with "—" for 2020 and 2022). Since the counterfactual analysis covers all four years, the donation revenue for all years should be reported.

### m8. GBM vs. RF Performance Claim
The text states "Gradient Boosting achieved the highest overall performance" but both GBM and RF have identical AUC (0.861). The edge is only in F1 (0.718 vs. 0.713) and accuracy (0.781 vs. 0.775). This should be acknowledged: "Gradient Boosting achieved the highest F1 and accuracy scores, with AUC tied with Random Forest at 0.861."

### m9. ITS Limitation — Single Pre-Intervention Point
The paper commendably acknowledges this limitation (Bernal et al. recommend ≥8 pre-intervention points). However, the ITS results are presented prominently in the abstract and conclusions without this qualification. Consider adding a brief caveat when citing ITS results in the abstract/conclusions (e.g., "though based on a limited pre-intervention period").

### m10. Unused Figures
The `figures/` directory contains `fig_ml_comparison.png` and `fig_shap_temporal.png` which are not referenced in the manuscript. If these contain relevant results (e.g., ROC curves, temporal SHAP patterns), consider including them. If not needed, remove them from the submission package to avoid confusion.

### m11. LPM Heteroskedasticity
The paper uses a linear probability model (LPM) for binary outcomes. While clustering at the hospital level provides heteroskedasticity-robust standard errors, a brief explicit mention that clustered SEs address the mechanical heteroskedasticity of LPM would pre-empt reviewer concerns.

### m12. Cross-Validation: Random vs. Temporal Splits
The paper correctly notes that random (non-temporal) splits were used and that the goal is SHAP interpretability rather than prospective forecasting. However, this means 2023 data can "predict" 2019 deficits, which inflates measured AUC. The suggestion in the paper to "evaluate temporal baselines" in future work is good but could be briefly implemented as a robustness check before submission.

### m13. 2024 Doctor Resignation — Speculative Link
The Discussion mentions: "The financial pressures documented in this study may have contributed to the conditions underlying the 2024 Korean trainee doctor mass resignation." While appropriately hedged, this claim is entirely unsupported by the data and could be seen as politically motivated. Consider softening further or removing if PeerJ reviewers may object to speculation.

---

## Reference Verification

| Bib Key | Authors (Bib) | Title | Journal/Year | Verified? | Notes |
|---------|---------------|-------|-------------|-----------|-------|
| `who2020covid` | WHO | Situation Report 51 | WHO, 2020 | ✅ | Institutional report |
| `cutler2020covid` | Cutler & Summers | The COVID-19 Pandemic and the $16 Trillion Virus | JAMA 324(15), 2020 | ✅ | PMID:33044484 |
| `khullar2020covid` | Khullar, Bond, Schpero | COVID-19 and the Financial Health of US Hospitals | JAMA 323(21), 2020 | ✅ | PMID:32364565 |
| `aha2020hospitals` | AHA | Hospitals Face Unprecedented Financial Pressures | AHA Bulletin, 2020 | ✅ | Institutional report |
| **`bai2023changes`** | **Bai, Patel, Engel, Gee, Zare** | Changes in US Hospital Financial Performance... | **JAMA Health Forum 4(7), 2023** | ❌ **WRONG** | **Real authors: Gidwani & Damberg; real ID: e231928** |
| `kaufman2016rising` | Kaufman et al. | Rising Rate of Rural Hospital Closures | J Rural Health 32(1), 2016 | ✅ | Well-known paper |
| `oecd2023health` | OECD | Health at a Glance 2023 | OECD Publishing, 2023 | ✅ | Institutional report |
| `oecd2021health` | OECD | Health at a Glance 2021 | OECD Publishing, 2021 | ✅ | Institutional report |
| `lee2024impact` | Lee, Ji-Hoon | Impact of COVID-19 on Financial Performance... | Medicine 103(34), 2024 | ✅ | PMID:39183435 |
| `korea2024budget` | MOHW Korea | 2024 Health and Welfare Budget Overview | MOHW Reports, 2024 | ✅ | Government report |
| `hcfmupdates2023` | HIRA | Hospital Financial Management Updates | HIRA, 2023 | ✅ | Institutional report |
| `kornai1986soft` | Kornai | The Soft Budget Constraint | Kyklos 39(1), 1986 | ✅ | Classic reference |
| `dafny2005hospital` | Dafny | How Do Hospitals Respond to Price Changes? | AER 95(5), 2005 | ✅ | Well-known |
| `berwick2012eliminating` | Berwick & Hackbarth | Eliminating Waste in US Health Care | JAMA 307(14), 2012 | ✅ | PMID:22535858 |
| `altman1968financial` | Altman | Financial Ratios, Discriminant Analysis... | J Finance 23(4), 1968 | ✅ | Classic |
| `ohlson1980financial` | Ohlson | Financial Ratios and Probabilistic Prediction... | J Accounting Research 18(1), 1980 | ✅ | Classic |
| `breiman2001random` | Breiman | Random Forests | Machine Learning 45(1), 2001 | ✅ | Classic |
| `friedman2001greedy` | Friedman | Greedy Function Approximation | Annals of Statistics 29(5), 2001 | ✅ | Classic |
| `chen2016xgboost` | Chen & Guestrin | XGBoost: A Scalable Tree Boosting System | KDD 2016 | ✅ | Well-known |
| `hastie2009elements` | Hastie, Tibshirani, Friedman | Elements of Statistical Learning | Springer, 2009 | ✅ | Classic textbook |
| `lundberg2017unified` | Lundberg & Lee | A Unified Approach to Interpreting Model Predictions | NeurIPS 2017 | ✅ | Well-known |
| `shapley1953value` | Shapley | A Value for n-Person Games | 1953 | ✅ | Classic |
| `wilcoxon1945individual` | Wilcoxon | Individual Comparisons by Ranking Methods | Biometrics Bulletin 1(6), 1945 | ✅ | Classic |
| `mcnemar1947note` | McNemar | Note on the Sampling Error... | Psychometrika 12(2), 1947 | ✅ | Classic |
| `kruskal1952use` | Kruskal & Wallis | Use of Ranks in One-Criterion Variance Analysis | JASA 47(260), 1952 | ✅ | Classic |
| `conover1999practical` | Conover | Practical Nonparametric Statistics | Wiley, 1999 | ✅ | Classic textbook |
| `wooldridge2010econometric` | Wooldridge | Econometric Analysis of Cross Section and Panel Data | MIT Press, 2010 | ✅ | Classic textbook |
| `angrist2009mostly` | Angrist & Pischke | Mostly Harmless Econometrics | Princeton, 2009 | ✅ | Classic textbook |
| `bernal2017interrupted` | Bernal, Cummins, Gasparrini | Interrupted Time Series Regression... | IJE 46(1), 2017 | ✅ | Well-known |
| `hosmer2013applied` | Hosmer, Lemeshow, Sturdivant | Applied Logistic Regression | Wiley, 2013 | ✅ | Classic textbook |
| `pedregosa2011scikit` | Pedregosa et al. | Scikit-learn: Machine Learning in Python | JMLR 12, 2011 | ✅ | Standard cite |
| `stone1974cross` | Stone | Cross-Validatory Choice... | JRSS-B 36(2), 1974 | ✅ | Classic |
| `hanley1982meaning` | Hanley & McNeil | Meaning and Use of the Area Under a ROC Curve | Radiology 143(1), 1982 | ✅ | Classic |
| `fawcett2006introduction` | Fawcett | An Introduction to ROC Analysis | PRL 27(8), 2006 | ✅ | Well-known |
| `chawla2002smote` | Chawla et al. | SMOTE: Synthetic Minority Over-sampling | JAIR 16, 2002 | ✅ | Classic |
| `rosenbaum1983central` | Rosenbaum & Rubin | Central Role of the Propensity Score | Biometrika 70(1), 1983 | ✅ | Classic |

**Summary: 34/35 references verified. 1 reference (`bai2023changes`) has WRONG authors and page number — likely AI-hallucinated.**

---

## Statistics Consistency Check

### Abstract ↔ Tables
| Claim (Abstract) | Table Source | Match? |
|---|---|---|
| Deficit 35.2% → 69.1% | Table 2 | ✅ |
| McNemar p = 4.91 × 10⁻¹¹ | Table 2 notes | ✅ |
| Revenue +23.1%, Cost +29.7% | Table 2 | ✅ |
| Labor costs 48.1% of 6.773T KRW | Table 3 | ✅ (but see M4 arithmetic) |
| Counterfactual 83.6% vs actual 26.1% (2021) | Table 4 | ✅ |
| FE COVID p = 0.663 | Table 5, Model 3 | ✅ |
| FE post-subsidy +13.6pp, p = 0.003 | Table 5, Model 3 | ✅ |
| ITS +28.9pp, p < 0.001 | Table 6, Model B | ✅ |
| ITS level shift +43.9pp, p < 0.001 | Table 6, Model C | ✅ |
| GBM AUC = 0.861 | Table 7 | ✅ |

### Internal Arithmetic
| Check | Result |
|---|---|
| 27 + 138 = 165 hospitals | ✅ |
| 165 × 5 = 825 obs | ✅ |
| Panel % (16.4 + 83.6 = 100) | ✅ |
| Establishment % (44.8 + 25.5 + 21.2 + 8.5 = 100.0) | ✅ |
| Revenue growth: (1736-1410)/1410 = 23.1% | ✅ |
| Cost growth: (1795-1384)/1384 = 29.7% | ✅ |
| Op margin 2019: (1410-1384)/1410 = 1.84% ≈ 1.83% | ✅ (rounding) |
| Op margin 2023: (1736-1795)/1736 = −3.40% ≈ −3.39% | ✅ (rounding) |
| Cost decomp: 3.259 + 2.365 + 1.147 = 6.771 ≠ 6.773 | ❌ See M4 |
| McNemar: 63 new deficit − 7 recovered = 56 net; 58→114 (Δ56) | ✅ |
| Subsidy masking: 83.6 − 26.1 = 57.5pp (2021) | ✅ |
| Subsidy masking: 81.2 − 46.7 = 34.5pp (2020) | ✅ |
| Tertiary 2019: 66.7% × 27 = 18 hospitals; General: 29.0% × 138 = 40; Total: 58/165 = 35.2% | ✅ |
| Tertiary 2023: 59.3% × 27 = 16; General: 71.0% × 138 = 98; Total: 114/165 = 69.1% | ✅ |

### FE/ITS Fix Verification
The task notes a prior fix for confusing FE (+13.6pp) with ITS (+28.9pp). Checked all occurrences:

| Location | FE Attribution | ITS Attribution | Correct? |
|---|---|---|---|
| Abstract | +13.6pp, p=0.003 (FE) | +28.9pp, p<0.001 (ITS) | ✅ |
| Introduction (contribution #3) | +13.6pp, p=0.003 (FE) | +28.9pp, p<0.001 (ITS) | ✅ |
| Discussion §5.3 | +13.6pp (FE) | +28.9pp (ITS Model B) | ✅ |
| Conclusions §6 | +13.6pp, p=0.003 (FE) | +28.9pp, p<0.001 (ITS) | ✅ |

**The FE/ITS fix is consistently applied throughout the manuscript.**

---

## PeerJ Format Compliance

| Requirement | Present? | Notes |
|---|---|---|
| Line numbering | ✅ | `\linenumbers` |
| Double spacing | ✅ | `\doublespacing` |
| Abstract | ✅ | ~200 words, comprehensive |
| Keywords | ✅ | 10 keywords listed |
| Structured sections (IMRD) | ✅ | Standard structure |
| Data Availability Statement | ✅ | KHIDI portal URL provided |
| Author Contributions (CRediT) | ✅ | Both authors listed with roles |
| Competing Interests | ✅ | None declared |
| Funding Statement | ✅ | No external funding |
| Acknowledgments | ✅ | Brief, appropriate |
| Ethics Statement | ❌ | Missing — see m4 |
| Declaration of AI Use | ✅ | Present (PeerJ policy compliant) |
| References (numbered) | ✅ | `unsrtnat` with `numbers` option |

---

## Methodology Assessment

### Panel Fixed Effects (Experiments 3)
- **Appropriate:** FE controls for time-invariant hospital heterogeneity ✅
- **LPM justified:** Incidental parameters problem with FE logit in short panels (T=5) is a valid reason ✅
- **Clustered SEs:** At hospital level, appropriate ✅
- **Mediation interpretation:** Well-explained footnote about COVID coefficient becoming significant when subsidy ratio removed ✅

### Interrupted Time Series (Experiment 4)
- **Major concern:** Single pre-intervention year (2019) severely limits ITS inference (see M1)
- **Triangulation approach:** Using ITS alongside FE is a reasonable mitigation strategy ✅
- **Model C specification:** Equation/table mismatch (see M3)

### Machine Learning (Experiment 6)
- **Appropriate models:** LR/RF/GBM is a standard comparison set ✅
- **SHAP interpretation:** Well-executed and clearly presented ✅
- **Cross-validation concern:** Random splits with temporal data inflate performance (acknowledged) ✅
- **No hyperparameter tuning:** Stated as deliberate choice for reproducibility ✅

### Counterfactual Analysis (Experiment 2)
- **Simple and transparent:** Using hospital's own 2019 donation revenue as baseline ✅
- **Limitations acknowledged:** Some donation revenue may be non-COVID ✅
- **Compelling finding:** 57.5pp masking effect in 2021 is the paper's most striking result

---

## AI Hallucination Assessment

| Indicator | Finding |
|---|---|
| Fabricated references | **YES — `bai2023changes` has wrong authors and page number** (see C1) |
| Impossible statistics | No — all checked statistics are internally consistent |
| Fake institutional details | No — KHIDI/HASPA, NHIS, Medical Service Act Art. 62 all verifiable |
| Implausible claims | No — findings are within reasonable bounds |
| Overly fluent filler text | Some discussion paragraphs are verbose but substantive |
| Circular reasoning | The mediation interpretation footnote prevents the most obvious circularity trap |

**One confirmed hallucination pattern in references. No other hallucination indicators detected.**

---

## Author Affiliations

| Author | Specified | In Manuscript | Match? |
|---|---|---|---|
| Yongjun Kim | Dept. of Software, Ajou University, Suwon 16499 | Department of Software, Ajou University, Suwon 16499, Republic of Korea | ✅ |
| Eun Jung Sun | Dept. of Accounting, Hannam University, Daejeon 34430 | Department of Accounting, **College of Economics and Business Administration**, Hannam University, Daejeon 34430, Republic of Korea | ✅ (extra college-level detail; see m5) |

---

## Summary of All Issues

### Critical (Must fix before submission)
1. **C1:** Reference `bai2023changes` — wrong authors and page number (AI hallucination)

### Major (Should fix before submission)
2. **M1:** ITS "pre-existing improving trend" contradicts subsidy masking finding
3. **M2:** "Funding acquisition" in Author Contributions contradicts Funding section
4. **M3:** Equation 4 includes interaction term not reported in Table 6
5. **M4:** Cost decomposition components sum to 6.771, not 6.773
6. **M5:** Missing R² within (Tables 5–6) and accuracy (Table 7)

### Minor (Recommended fixes)
7. **m1:** XGBoost citation for scikit-learn implementation
8. **m2:** "Revenue–cost scissors" should be flagged as novel terminology earlier
9. **m3:** "Convergence" overstates agreement between 2× different coefficients
10. **m4:** No ethics/IRB statement (PeerJ requirement)
11. **m5:** Extra college-level detail in Eun Jung Sun affiliation
12. **m6:** Table 2 has many empty cells
13. **m7:** Table 4 has incomplete donation revenue data
14. **m8:** GBM vs RF performance claim when AUC is identical
15. **m9:** ITS limitation not mentioned in abstract/conclusions
16. **m10:** Unused figures in submission directory
17. **m11:** LPM heteroskedasticity note
18. **m12:** Random vs temporal CV splits
19. **m13:** 2024 doctor resignation — speculative and unsupported

---

## Overall Recommendation

### **FIX THEN SUBMIT**

The paper makes a valuable and policy-relevant contribution documenting the post-subsidy financial crisis in Korean hospitals. The data are rich, the methodology is multi-pronged, and the narrative is compelling. However, the fabricated reference (C1) is a submission-blocking issue that could trigger a desk rejection or, if discovered post-publication, an erratum/retraction. The internal inconsistency between the ITS interpretation and subsidy masking findings (M1) is the most significant intellectual issue and requires reframing. The remaining major and minor issues are straightforward to fix.

After addressing the critical and major issues (estimated effort: 2–4 hours), this paper should be competitive for PeerJ. The scope, data quality, and analytical depth are appropriate for the journal's standards.
