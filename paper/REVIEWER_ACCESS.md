# Simulated Peer Review — IEEE Access

**Paper:** "An Explainable Machine Learning Framework for Organizational Financial Distress Detection: Evidence from Korean Hospital Panel Data"
**Simulated date:** 2026-03-29

---

## Reviewer 1: ML/XAI Expert

**Expertise:** Machine learning, explainable AI, model evaluation
**Overall Recommendation: MAJOR REVISION**

### Strengths

1. **Rigorous evaluation protocols.** The paper correctly identifies within-entity data leakage in panel data and employs Group K-Fold cross-validation. The three-protocol comparison (Group K-Fold, temporal, random CV) is well-designed and informative. The 0.017 AUC gap quantifying leakage is a useful methodological contribution.

2. **SHAP variance-vs-effect-size insight.** The reconciliation of SHAP rankings vs. logistic regression coefficients (Section V.B.3) is genuinely insightful and underappreciated in the literature. The explanation that low-variance features rank low in SHAP despite strong per-unit effects is a valuable pedagogical contribution.

3. **Compositional awareness.** Flagging that cost ratios are compositionally constrained and may produce unstable individual SHAP attributions shows methodological maturity.

4. **Reproducibility.** Fixed hyperparameters (no tuning), specified random seed, Python/library versions, and code availability are commendable.

### Weaknesses

1. **🔴 The abstract contains a factual error.** Line 48 states "Gradient Boosting achieves AUC = 0.840 ... outperforming XGBoost (0.842)." 0.840 < 0.842. XGBoost outperforms GB, not the other way around. This is corrected in the results section but the abstract is wrong. If SHAP was run on GB, why not on XGBoost (the actual best model)?

2. **🔴 Extremely limited model comparison.** Only 4 models are compared, all from the pre-2016 era. No neural baselines (TabNet, FT-Transformer, NODE), no LightGBM, no CatBoost, no SVM. In 2026, IEEE Access reviewers expect at least one attention-based tabular model. The claim of "multi-model comparison" with only LR/RF/GB/XGB is weak.

3. **🔴 No hyperparameter tuning at all.** The authors argue this "maximizes reproducibility," but it also means the comparison is unfair — some models may be more sensitive to defaults than others. At minimum, a brief grid search with nested CV should be performed to confirm the ranking holds. Without it, the model comparison is unreliable.

4. **🔴 No ablation study.** 11 features are hand-selected via "domain knowledge." There is no ablation showing which features matter, no comparison with automatic feature selection (LASSO, Boruta, recursive elimination), and no test of what happens when endogenous features (year, subsidy_ratio) are removed — despite the authors themselves flagging this as a concern. This is a significant gap in a paper proposing a "framework."

5. **⚠️ "Framework" novelty is questionable.** The four stages (feature engineering → model training → SHAP → validation) describe what virtually every applied ML paper does. Calling this a "framework" and claiming it as a contribution requires either (a) software/library release, or (b) formal abstraction with APIs/interfaces. As written, it reads more like a well-organized methodology section than a reusable framework. The framework has been tested on exactly one dataset.

6. **⚠️ SHAP analysis is standard.** Global bar plot + beeswarm plot is the default SHAP tutorial output. No SHAP interaction values, no SHAP dependence plots, no local explanation case studies (e.g., explaining why Hospital X was misclassified). For a paper with "Explainable" in the title, the XAI analysis is surprisingly shallow.

7. **⚠️ AUC = 0.840 is moderate.** For a binary classification task with 11 features on 825 observations, AUC of 0.84 is decent but not exceptional. The temporal validation (0.780) is mediocre. This should be contextualized against SOTA financial distress prediction results (typically 0.90+ on corporate data).

8. **Minor:** The paper uses "XML" (Explainable Machine Learning) as an acronym, which conflicts with the widely-known eXtensible Markup Language. Consider "XML framework" → "EML framework" or just "Explainable ML framework."

### Required Revisions

1. Fix the abstract error (GB vs XGBoost).
2. Add at least 2 modern baselines (LightGBM + one neural tabular model).
3. Conduct ablation study: remove features one-by-one or in groups, report AUC change.
4. Run SHAP on the actual best model (XGBoost, not GB), or justify why GB was chosen.
5. Add SHAP interaction analysis or dependence plots for top features.
6. Add at least one hyperparameter sensitivity analysis.
7. Either release the framework as a library/package, or tone down the "framework" contribution claim.

---

## Reviewer 2: Financial Distress Prediction Expert

**Expertise:** Corporate finance, bankruptcy prediction, hospital finance, panel econometrics
**Overall Recommendation: MINOR REVISION**

### Strengths

1. **Novel application domain.** The extension of ML distress prediction to non-market organizations (hospitals) is a genuine and important contribution. The observation that existing corporate bankruptcy models rely on stock market signals that don't exist for non-market entities is well-articulated and fills a real gap.

2. **Excellent data and natural experiment.** The COVID-19 subsidy injection/withdrawal creates a quasi-experimental setting that is rare and valuable. The balanced panel of 165 hospitals over 5 years with 236 line items is a high-quality dataset. The near-census coverage strengthens external validity within the Korean hospital sector.

3. **Counterfactual analysis is the best part.** The subsidy-adjusted distress trajectories (Table 6, Fig. 4) are the paper's most valuable contribution. The 57.5 pp masking effect quantification is striking and policy-relevant. The concept of "transfer masking" has broad applicability beyond healthcare.

4. **Econometric triangulation is sound.** Using panel FE regression to validate SHAP-identified features is methodologically rigorous. The mediation analysis (Model 3a → 3b coefficient reduction) showing how the post-subsidy effect operates through cost/subsidy channels is well-designed.

5. **Revenue-cost scissors mechanism.** The 23.1% revenue vs. 29.7% cost growth characterization, with the cost decomposition (48.1% labor, 34.9% material, 16.9% admin), provides genuine domain insight.

6. **Honest about limitations.** The paper explicitly flags endogeneity concerns, ITS limitations (single pre-year), survivorship bias, and subsidy proxy imprecision.

### Weaknesses

1. **🔴 Binary deficit target is overly simplistic.** Net income < 0 is a crude proxy for "financial distress." A hospital with NI = -1 KRW is not meaningfully in distress. Better alternatives exist:
   - Multi-year consecutive deficits (e.g., 2+ years of NI < 0)
   - Operating margin below threshold (e.g., < -5%)
   - Altman-style Z-score adapted for hospitals
   - Continuous target (operating margin) with regression instead of classification
   The current binary target conflates marginal accounting losses with genuine financial distress.

2. **🔴 Subsidy_ratio endogeneity is underaddressed.** The authors correctly flag that subsidy_ratio has a "near-mechanical relationship with the deficit outcome" but then include it anyway. If donation revenue directly enters net income, then subsidy_ratio is mechanically endogenous — it's not a predictor, it's a component of the outcome. The counterfactual analysis partially addresses this, but the primary ML model should be re-run excluding subsidy_ratio (or at least this should be shown as a robustness check).

3. **⚠️ No lag structure.** All features are contemporaneous with the target. In practice, financial distress prediction is useful only when predictors \emph{precede} the outcome. A 1-year lag structure (predicting year $t$ deficit from year $t-1$ features) would be far more practically relevant. The current setup essentially asks "can you tell if a hospital is in deficit from its current-year financials?" — which is less useful than "can you predict next year's deficit?"

4. **⚠️ The counterfactual assumes no behavioral response.** The subsidy-removal counterfactual (Eq. 1) assumes hospitals would not change behavior if subsidies were absent. In reality, hospitals receiving subsidies may have altered spending, hiring, and investment decisions. This is acknowledged in a footnote but deserves more discussion given it's a key finding.

5. **⚠️ Hospital type categories are coarse.** "University," "Public," "Medical corporation," "Other" misses important variation. Private vs. public university hospitals differ enormously. Hospital systems vs. standalone hospitals face different financial dynamics. Region/urbanicity (Seoul vs. rural) is absent and likely important.

6. **Minor:** The paper cites Kornai's "soft budget constraint" concept (1986) in a healthcare context — this is appropriate but could be developed more. Hospitals are classic soft-budget-constraint entities, and this theoretical framing strengthens the paper's argument. Consider expanding this connection.

7. **Minor:** Revenue is in 억원 (hundred million KRW) in tables but 조 (trillion) in text for costs. Inconsistent monetary units may confuse readers.

### Required Revisions

1. Add robustness check with alternative distress definitions (multi-year deficit, margin threshold).
2. Show model performance excluding subsidy_ratio and year features.
3. Discuss why no lag structure was used, or add lagged-feature model as robustness check.
4. Expand discussion of behavioral response assumption in counterfactual analysis.
5. Standardize monetary units across tables and text.

---

## Reviewer 3: IEEE Access Editor

**Expertise:** Scope fit, format compliance, presentation quality, reproducibility standards
**Overall Recommendation: MINOR REVISION**

### Strengths

1. **Scope fit.** The paper addresses explainable AI for financial applications, which falls squarely within IEEE Access's multidisciplinary scope covering both computing methodologies and application domains.

2. **Well-structured.** The paper follows a clear logical arc: related work → framework → experimental setup → results → discussion → conclusion. The four-stage framework provides an organizing principle that readers can follow.

3. **Comprehensive results.** The paper presents ML results, SHAP analysis, counterfactual analysis, subgroup analysis, and econometric validation — more thorough than typical single-method papers.

4. **Good scholarly practices.** Data availability statement, AI declaration, author contributions (CRediT-style), ORCID, and code repository are all present.

5. **Writing quality.** The prose is clear, precise, and well-organized. Technical concepts are explained without excessive jargon. The paper is readable by a broad audience.

### Weaknesses

1. **🔴 Missing Conflict of Interest statement.** IEEE Access requires all submissions to include a COI declaration. This is absent. Must be added.

2. **🔴 Missing Funding statement.** No acknowledgment of funding sources or an explicit "no funding" declaration. If Sun's role includes "Funding acquisition" (per Author Contributions), then some funding must exist and should be declared.

3. **🔴 Broken figure reference.** `Fig.~\ref{fig:trajectory}` in Section III references a non-existent figure. This will compile to "Fig. **??**" — an obvious defect.

4. **🔴 Unreferenced table.** Table 9 (ITS results, `tab:its_results`) is never referenced in the running text. Every table must be cited at least once.

5. **⚠️ Paper length.** At approximately 9,500 words (excluding references and bios), this is within IEEE Access limits but on the longer side. The ITS analysis (Section V.E, Table 9) feels tacked on and could be moved to supplementary material to tighten the narrative.

6. **⚠️ Figure quality untested.** Cannot verify resolution/readability of PNG figures. IEEE Access requires minimum 300 DPI. Ensure all figures meet this standard.

7. **⚠️ Author bio photos.** `kim_photo.jpg` and `sun_photo.jpg` exist but dimensions/quality were not verified. IEEE Access prefers 1in × 1.25in headshots.

8. **⚠️ Second author ORCID missing.** IEEE Access encourages (does not mandate) ORCID for all authors. Sun's ORCID should be added.

9. **Minor:** The acronym "XML" for "Explainable Machine Learning" will confuse readers familiar with the markup language. Consider an alternative.

10. **Minor:** The `\EOD` command before `\end{document}` is non-standard and may cause compilation issues depending on the template version.

### Required Revisions

1. Add Conflict of Interest declaration.
2. Add Funding statement (or explicit "no funding" note).
3. Fix or remove `\ref{fig:trajectory}` — either add the figure or rewrite the sentence.
4. Add `\ref{tab:its_results}` reference in the ITS results text (Section V.E).
5. Verify all figure files are ≥300 DPI.
6. Add Sun's ORCID.

---

## Consolidated Verdict

| Reviewer | Recommendation | Key Concern |
|----------|---------------|-------------|
| R1 (ML/XAI) | **Major Revision** | Weak baselines, no ablation, "framework" novelty thin |
| R2 (Finance) | **Minor Revision** | Binary target crude, subsidy endogeneity, no lag structure |
| R3 (Editor) | **Minor Revision** | Missing mandatory IEEE sections, broken references |

### Overall Assessment: **MAJOR REVISION**

The paper addresses a genuinely important problem (ML for non-market organizational distress) with a solid dataset and thoughtful methodology. The counterfactual/masking analysis and SHAP-econometric reconciliation are real contributions. However, the ML methodology is dated (4 classical models only), lacks ablation and robustness testing, and the "framework" claim needs stronger support. The abstract contains a factual error (GB does not outperform XGBoost), mandatory IEEE Access sections are missing, and there are broken LaTeX references.

### Priority Action Items

**Before re-submission (blocking):**
1. Fix abstract error (GB vs XGBoost AUC claim)
2. Fix `\ref{fig:trajectory}` — add figure or remove reference
3. Add `\ref{tab:its_results}` in text
4. Add Conflict of Interest declaration
5. Add Funding statement
6. Add Sun's ORCID

**For substantive revision:**
7. Add 2+ modern ML baselines (LightGBM, TabNet/FT-Transformer)
8. Ablation study: feature groups and individual features
9. Robustness check excluding subsidy_ratio and year
10. Robustness check with alternative distress definitions
11. SHAP dependence plots or interaction analysis
12. Discuss lag structure absence (or add lagged model)

**Nice to have:**
13. Hyperparameter sensitivity analysis
14. Local explanation case studies (individual hospital SHAP waterfalls)
15. Release framework as installable package
16. Rename "XML" to avoid markup language confusion

---

### Is the XAI Framing Convincing?

**Partially.** The paper does a good job explaining *why* XAI matters for organizational distress (stakeholders need actionable explanations, not just predictions). The SHAP-regression reconciliation and counterfactual analysis go beyond typical "we ran SHAP" papers. However:

- The actual XAI analysis (bar plot + beeswarm) is standard SHAP tutorial output
- No SHAP interaction values, no dependence plots, no local case studies
- The "framework" contribution is really just "good methodology" — there's no software artifact
- The paper is fundamentally a hospital finance paper with an ML/XAI lens, not an XAI paper with hospital finance as testbed. This isn't necessarily bad — IEEE Access accepts applied papers — but the title and framing promise more XAI depth than delivered

**Recommendation:** Either deepen the XAI analysis (interaction effects, case studies, comparison of explanation methods) or reframe the paper's contribution as being about the domain application and methodological rigor (Group K-Fold, counterfactual analysis) rather than XAI novelty.
