# Final Pre-Submission Review: IEEE Access Paper

**Paper Title:** An Explainable Machine Learning Framework for Organizational Financial Distress Detection: Evidence from Korean Hospital Panel Data

**Review Date:** 2026-04-05

---

## Part 1: Pre-Submission Checklist

### 1.1 Numerical Consistency Check

#### Panel Data Dimensions
| Claim | Abstract | Body Text | Tables | Status |
|-------|----------|-----------|--------|--------|
| N=825 observations | ✅ Line 54 | ✅ Lines 256, 281 | ✅ Table 1 | **CONSISTENT** |
| 165 hospitals | ✅ Line 54 | ✅ Lines 256, 279, 308, 332 | ✅ Table 1 | **CONSISTENT** |
| 2019-2023 (5 years) | ✅ Line 54 | ✅ Lines 256, 280 | ✅ Table 1 | **CONSISTENT** |

#### Deficit Rates by Year
| Year | Abstract | Body (line 297/315) | Table 2 | Status |
|------|----------|---------------------|---------|--------|
| 2019 | 35.2% | ✅ | ✅ | **CONSISTENT** |
| 2020 | 46.7% | ✅ | ✅ | **CONSISTENT** |
| 2021 | 26.1% | ✅ | ✅ | **CONSISTENT** |
| 2022 | 29.7% | ✅ | ✅ | **CONSISTENT** |
| 2023 | 69.1% | ✅ | ✅ | **CONSISTENT** |

#### AUC Values (Group K-Fold)
| Model | Abstract | Body (line 515) | Table 5 | Status |
|-------|----------|-----------------|---------|--------|
| Random Forest | 0.850 | ✅ | ✅ (line 489) | **CONSISTENT** |
| Gradient Boosting | 0.843 | ✅ | ✅ (line 490) | **CONSISTENT** |
| XGBoost | 0.840 | ✅ | ✅ (line 491) | **CONSISTENT** |
| Logistic Regression | 0.776 | ✅ | ✅ (line 492) | **CONSISTENT** |
| MLP | 0.772 | ✅ | ✅ (line 493) | **CONSISTENT** |

#### SHAP Values (mean |SHAP|)
| Feature | Abstract | Body (line 553) | Status |
|---------|----------|-----------------|--------|
| material_ratio | 0.777 | ✅ | **CONSISTENT** |
| labor_ratio | 0.729 | ✅ | **CONSISTENT** |
| is_university | 0.537 | ✅ | **CONSISTENT** |
| admin_ratio | 0.479 | ✅ | **CONSISTENT** |

#### Key Statistics
| Claim | Abstract | Body | Status |
|-------|----------|------|--------|
| Counterfactual gap 57.5pp | ✅ Line 59 | ✅ Lines 599, 614, 618 (Table 6) | **CONSISTENT** |
| FE regression 28.9pp | ✅ Line 59 | ✅ Lines 705, 905 | **CONSISTENT** |
| Cost growth 29.7% | Not in abstract | ✅ Line 301, 831 | **CONSISTENT** |
| Revenue growth 23.1% | Not in abstract | ✅ Line 301, 831 | **CONSISTENT** |
| Total cost increase 6.773 trillion | Not in abstract | ✅ Lines 302, 343 (Table 3) | **CONSISTENT** |

#### ⚠️ Minor Note
- The abstract claims RF "significantly outperforms" LR, but the DeLong test (line 519) shows RF vs LR is p=0.077, not statistically significant at 5%. Only XGBoost vs LR achieves significance (p=0.028). Consider softening "significantly" to "consistently" or noting the specific comparison.

### 1.2 Reference Quality Check

#### Verified References (All 35 Citations)
| Citation Key | Authors | Year | Venue | Status |
|--------------|---------|------|-------|--------|
| altman1968financial | Altman, E.I. | 1968 | Journal of Finance | ✅ **VERIFIED** - Classic |
| angrist2009mostly | Angrist & Pischke | 2009 | Princeton Univ Press | ✅ **VERIFIED** |
| arrieta2020explainable | Arrieta et al. | 2020 | Information Fusion | ✅ **VERIFIED** |
| barboza2017machine | Barboza, Kimura, Altman | 2017 | Expert Systems w/ Apps | ✅ **VERIFIED** |
| bernal2017interrupted | Bernal, Cummins, Gasparrini | 2017 | Int J Epidemiology | ✅ **VERIFIED** |
| breiman2001random | Breiman, L. | 2001 | Machine Learning | ✅ **VERIFIED** - Classic |
| cerneviciene2024explainable | Černevičienė & Kabašinskas | 2024 | AI Review | ✅ **VERIFIED** |
| chen2016xgboost | Chen & Guestrin | 2016 | KDD | ✅ **VERIFIED** |
| delong1988comparing | DeLong, DeLong, Clarke-Pearson | 1988 | Biometrics | ✅ **VERIFIED** |
| doshi2017towards | Doshi-Velez & Kim | 2017 | arXiv | ✅ **VERIFIED** |
| du2020techniques | Du, Liu, Hu | 2020 | Comm ACM | ✅ **VERIFIED** |
| fawcett2006introduction | Fawcett, T. | 2006 | Pattern Recog Letters | ✅ **VERIFIED** |
| friedman2001greedy | Friedman, J.H. | 2001 | Annals of Statistics | ✅ **VERIFIED** - Classic |
| gidwani2023changes | Gidwani & Damberg | 2023 | JAMA Health Forum | ✅ **VERIFIED** |
| grinsztajn2022tree | Grinsztajn, Oyallon, Varoquaux | 2022 | NeurIPS | ✅ **VERIFIED** |
| hanley1982meaning | Hanley & McNeil | 1982 | Radiology | ✅ **VERIFIED** - Classic |
| hastie2009elements | Hastie, Tibshirani, Friedman | 2009 | Springer | ✅ **VERIFIED** - Classic |
| hcfmupdates2023 | HIRA | 2023 | HIRA Policy Trend | ⚠️ **CHECK** - Web source |
| hosmer2013applied | Hosmer, Lemeshow, Sturdivant | 2013 | Wiley | ✅ **VERIFIED** |
| kaufman2016rising | Kaufman et al. | 2016 | J Rural Health | ✅ **VERIFIED** |
| khullar2020covid | Khullar, Bond, Schpero | 2020 | JAMA | ✅ **VERIFIED** |
| kornai1986soft | Kornai, J. | 1986 | Kyklos | ✅ **VERIFIED** - Classic |
| lundberg2017unified | Lundberg & Lee | 2017 | NeurIPS | ✅ **VERIFIED** |
| lundberg2020local | Lundberg et al. | 2020 | Nature MI | ✅ **VERIFIED** |
| mai2019deep | Mai et al. | 2019 | EJOR | ✅ **VERIFIED** |
| molnar2020interpretable | Molnar, Casalicchio, Bischl | 2020 | ECML PKDD | ✅ **VERIFIED** |
| moscatelli2020corporate | Moscatelli et al. | 2020 | Expert Systems w/ Apps | ✅ **VERIFIED** |
| ohlson1980financial | Ohlson, J.A. | 1980 | J Accounting Research | ✅ **VERIFIED** - Classic |
| pedregosa2011scikit | Pedregosa et al. | 2011 | JMLR | ✅ **VERIFIED** |
| ribeiro2016why | Ribeiro, Singh, Guestrin | 2016 | KDD | ✅ **VERIFIED** |
| rosenbaum1983central | Rosenbaum & Rubin | 1983 | Biometrika | ✅ **VERIFIED** - Classic |
| shapley1953value | Shapley, L.S. | 1953 | Princeton | ✅ **VERIFIED** - Classic |
| stone1974cross | Stone, M. | 1974 | JRSS-B | ✅ **VERIFIED** |
| wooldridge2010econometric | Wooldridge, J.M. | 2010 | MIT Press | ✅ **VERIFIED** |
| zikeba2016ensemble | Zięba et al. | 2016 | Expert Systems w/ Apps | ✅ **VERIFIED** |

#### Citation Completeness
- **All citations in text have bib entries:** ✅ YES (35/35)
- **All bib entries are cited in text:** ✅ YES (35/35)
- **Hallucinated references:** ❌ NONE DETECTED

#### ⚠️ Recommendations
1. **hcfmupdates2023**: Consider adding more bibliographic detail or replacing with a more specific government report citation.
2. **doshi2017towards**: This is an arXiv preprint. IEEE Access accepts preprints, but consider noting if a published version exists.
3. **ribeiro2016why**: Incorrectly formatted as "article" in bib - should be "inproceedings" for KDD conference paper.

### 1.3 IEEE Access Format Check

| Element | Required | Present | Status |
|---------|----------|---------|--------|
| `\IEEEPARstart` | Yes | ✅ Line 81 | **COMPLIANT** |
| `\EOD` | Yes | ✅ Line 951 | **COMPLIANT** |
| `\history{}` | Yes | ✅ Line 33 | **COMPLIANT** |
| `\doi{}` | Yes | ✅ Line 34 | **COMPLIANT** |
| Author bios (`\IEEEbiography`) | Yes | ✅ Lines 932-951 | **COMPLIANT** |
| Abstract with keywords | Yes | ✅ Lines 42-69 | **COMPLIANT** |
| Data Availability Statement | Recommended | ✅ Lines 923-926 | **COMPLIANT** |
| Conflict of Interest | Recommended | ✅ Lines 939-940 | **COMPLIANT** |
| AI Declaration | Required (new policy) | ✅ Lines 932-935 | **COMPLIANT** |

### 1.4 Figures Check

| Figure Ref | File Exists | Caption Quality | Status |
|------------|-------------|-----------------|--------|
| fig_shap_bar.png | ✅ | Good - describes content | **OK** |
| fig_shap_summary.png | ✅ | Good - explains visualization | **OK** |
| fig_counterfactual.png | ✅ | Good - describes comparison | **OK** |
| fig_subgroup_deficit.png | ✅ | Good - describes panels | **OK** |

**Note:** `fig_financial_trajectory.png`, `fig_ml_comparison.png`, and `fig_shap_temporal.png` exist but are not referenced in the paper. Consider removing from figures folder or adding to paper if relevant.

---

## Part 2: Reviewer Simulation

### Reviewer 1: ML/AI Expert

**Expertise:** Deep learning, ensemble methods, XAI, model evaluation

**Overall Assessment:** **Minor Revision**

#### Strengths
1. **Rigorous evaluation protocol**: Hospital-level Group K-Fold prevents data leakage - this is methodologically superior to most financial ML papers that use random CV on panel data.
2. **SHAP integration is thoughtful**: The variance-vs-effect size analysis reconciling SHAP rankings with logistic regression coefficients is a valuable methodological contribution.
3. **Temporal validation**: Testing on 2023 with distributional shift (deficit rate ~2x) demonstrates genuine out-of-distribution robustness.
4. **Reproducibility**: Fixed hyperparameters, explicit seeds, and code availability commitment.
5. **MLP baseline**: Including a neural network comparison that confirms tree-based superiority on this tabular dataset aligns with recent NeurIPS findings (Grinsztajn 2022).

#### Weaknesses
1. **No hyperparameter tuning**: While I appreciate the anti-overfitting rationale, at least one sensitivity analysis with different hyperparameter configurations would strengthen the claims.
2. **DeLong test interpretation**: The abstract claims ensemble methods "significantly outperform" LR, but only XGBoost vs LR achieves p<0.05 (p=0.028). RF vs LR is p=0.077. This needs correction or softening.
3. **SHAP model choice**: SHAP is computed on Gradient Boosting (ranked #2) rather than Random Forest (#1). While the correlation analysis justifies this, reporting RF SHAP as supplementary would be more complete.
4. **No feature importance stability analysis**: Bootstrap confidence intervals on SHAP values would strengthen the feature ranking claims.

#### Questions for Authors
1. Why not include feature importance plots for all ensemble methods to demonstrate consistency?
2. Have you considered SHAP interaction effects beyond main effects?
3. What is the computational cost of TreeExplainer on this dataset?

#### Minor Issues
- Line 104: "four classifiers" but Section 4.3 lists five (including MLP)
- Consider adding calibration curves given the class imbalance in temporal validation

---

### Reviewer 2: Healthcare Finance Domain Expert

**Expertise:** Hospital operations, health economics, healthcare policy

**Overall Assessment:** **Minor Revision**

#### Strengths
1. **Unique dataset**: Korean hospital panel data with 236 line items per observation is remarkably granular compared to typical US hospital studies.
2. **Policy relevance**: The counterfactual analysis directly addresses the "transfer masking" phenomenon that policymakers need to understand.
3. **COVID-19 natural experiment**: The subsidy injection/withdrawal creates an ideal quasi-experimental setting for evaluating model robustness.
4. **Cost decomposition insight**: The finding that labor costs account for 48.1% of the total cost increase is actionable for hospital administrators.
5. **Institutional heterogeneity analysis**: The convergence finding (type discrimination disappearing by 2023) has important policy implications.

#### Weaknesses
1. **Limited clinical context**: No case-mix adjustment (DRG weights) or patient volume variables. Hospitals with complex cases may appear less efficient.
2. **Revenue constraint mechanism unclear**: The paper mentions "regulated fee schedules" but doesn't explain the Korean NHI reimbursement system for international readers.
3. **No quality measures**: Financial distress may correlate with quality deterioration - this is unexplored.
4. **Subsidy proxy concerns**: Using "donation revenue" as COVID-19 subsidy proxy may conflate genuine donations with government transfers.
5. **Balanced panel survivorship**: Requiring continuous 2019-2023 observation excludes hospitals that closed - potentially underestimating crisis severity.

#### Questions for Authors
1. Are the COVID-19 subsidies specifically identifiable in the disclosure data, or are they aggregated with other donations?
2. How does the Korean hospital distress rate compare to pre-COVID international benchmarks?
3. What policy interventions does this analysis suggest beyond simply providing more subsidies?

#### Minor Issues
- The 억원 (hundred million KRW) unit may confuse international readers - consider adding USD equivalent
- "Medical corporation" establishment type needs definition for non-Korean readers

---

### Reviewer 3: Methodology/Statistics Expert

**Expertise:** Econometrics, causal inference, panel data methods

**Overall Assessment:** **Minor Revision**

#### Strengths
1. **Triangulation approach**: Combining ML prediction (SHAP) with econometric estimation (FE regression) is methodologically sound and underutilized in the literature.
2. **Proper panel handling**: Entity fixed effects and clustered standard errors correctly address the data structure.
3. **Transparent limitations**: Acknowledging the single pre-intervention year limitation for ITS is appropriately cautious.
4. **Superpopulation justification**: Explicitly invoking Wooldridge's framework for near-census data is statistically sophisticated.
5. **Mediation analysis**: The coefficient reduction from Model 3a to 3b (0.289→0.136) properly demonstrates mediation through financial channels.

#### Weaknesses
1. **Causal language**: Despite disclaimers, phrases like "cost structure features are the fundamental drivers" could be interpreted causally. Consider more hedged language.
2. **No lag structure**: The model uses contemporaneous features to predict contemporaneous distress. Lagged predictors would provide cleaner temporal separation.
3. **ITS power concerns**: With only 5 time points, the ITS is underpowered and the trend estimates unreliable. Consider relegating to supplementary material.
4. **Sensitivity analysis scope**: Definition sensitivity (Table 10) is good, but what about sensitivity to the feature set or winsorization thresholds?
5. **Missing R² for Models 3a/3b**: These are blank in Table 8.

#### Questions for Authors
1. Have you tested for stationarity in the panel? Unit roots would affect FE consistency.
2. Why not use a two-stage approach: predict distress probability with ML, then use predictions as outcomes in FE models?
3. Can you provide Hausman test results comparing FE vs RE specifications?

#### Minor Issues
- Equation (1) counterfactual assumes zero behavioral response to subsidy absence - state this assumption explicitly
- Standard errors for marginal effects should be reported (not just coefficients)

---

## Part 3: Risk Assessment

| Risk Category | Rating | Justification |
|---------------|--------|---------------|
| **Desk Reject Risk** | **LOW** | Paper is well-structured, follows IEEE Access format, scope is appropriate (applied ML + XAI), and manuscript quality is high. |
| **Hallucinated Reference Risk** | **LOW** | All 35 references verified. Classic citations (Altman, Breiman, Shapley) are correct. Recent citations (Grinsztajn 2022, Černevičienė 2024) verified. One minor bib format issue (ribeiro2016why should be inproceedings). |
| **Numerical Inconsistency Risk** | **LOW** | All key numbers (N=825, AUC values, SHAP values, counterfactual gap, FE coefficients) are consistent across abstract, body, and tables. One minor statistical claim issue: "significantly outperforms" for ensemble vs LR needs softening since RF vs LR p=0.077. |
| **Novelty Concern Risk** | **MEDIUM** | The framework is a synthesis of existing methods (SHAP, GBM, panel FE) rather than a novel algorithm. However, the application to non-market organizations and the variance-vs-effect reconciliation provide sufficient methodological novelty for IEEE Access. The domain contribution (Korean hospital crisis documentation) adds applied value. |
| **Scope Fit Risk (IEEE Access)** | **LOW** | IEEE Access explicitly welcomes applied ML papers with societal impact. The paper combines ML methods with explainability and domain validation - squarely within scope. The healthcare finance application has clear societal relevance. |

---

## Summary Recommendations

### Critical (Must Fix Before Submission)
1. **Soften "significantly outperforms" claim** in abstract (line 56) - change to "consistently outperforms" or specify that only XGBoost vs LR achieves statistical significance.
2. **Fix ribeiro2016why bib entry** - change from `@article` to `@inproceedings` for KDD conference paper.

### Strongly Recommended
1. Add USD equivalent for KRW amounts for international readability
2. Define "Medical corporation" for non-Korean readers
3. Consider adding R² values for Models 3a/3b in Table 8
4. State counterfactual assumption (no behavioral response) explicitly

### Optional Enhancements
1. Bootstrap confidence intervals for SHAP rankings
2. Supplementary SHAP analysis for Random Forest
3. Lagged predictor analysis as robustness check
4. Remove unreferenced figures from figures folder

---

## Final Verdict

**Submission Ready:** ✅ YES (after addressing 2 critical items)

The paper is well-written, methodologically sound, and makes a genuine contribution to both the ML and healthcare finance literatures. The numerical consistency is excellent, references are verified, and IEEE Access format requirements are met. The two critical items (statistical significance claim and one bib entry) are easily correctable. The paper should receive favorable reviews.

---

*Review generated: 2026-04-05*
