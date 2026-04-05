# REVIEWER SIMULATION — IEEE Access

**Paper:** "An Explainable Machine Learning Framework for Organizational Financial Distress Detection: Evidence from Korean Hospital Panel Data"  
**Manuscript ID:** [Simulated Review]  
**Date:** 2026-03-31

---

## Reviewer 1 — ML/XAI Expert

**Recommendation: Minor Revision**

### Summary
The paper proposes a four-stage explainable ML framework for organizational financial distress detection and instantiates it on Korean hospital panel data. The framework combines standard ML classifiers with SHAP interpretation, Group K-Fold cross-validation for panel data, and econometric validation. Results show RF AUC=0.850 under entity-level CV.

### Strengths

1. **Group K-Fold evaluation is methodologically sound.** The paper correctly identifies and addresses within-entity data leakage in panel ML — a mistake that permeates the applied ML literature. The 0.017 AUC gap quantification between random and group CV is a useful empirical contribution.

2. **SHAP–logistic regression reconciliation is insightful.** The variance-vs-effect size analysis explaining why subsidy_ratio ranks 7th in SHAP but 1st in LR is genuinely useful methodology. This is a non-obvious point that practitioners frequently miss.

3. **Honest limitations section.** The paper acknowledges single pre-intervention year for ITS, survivorship bias, endogeneity of year/subsidy features, and lack of hyperparameter tuning. This is refreshingly candid.

4. **Reproducibility.** Fixed seeds, explicit library versions, default hyperparameters, and a public GitHub repo make this highly reproducible.

### Weaknesses and Required Revisions

**W1 (Major): The "framework" claim is overclaimed.**
The four stages described (feature engineering → model training → SHAP → validation) are essentially the standard ML pipeline that every applied ML paper follows. Calling this a "reusable framework" implies novel architecture, but there is no software artifact, no API, no configurable pipeline. The paper describes a *methodology* or *protocol*, not a framework in the software engineering sense.

- **Required:** Either (a) release an actual configurable framework/library that others can plug their data into, or (b) soften the language from "framework" to "methodology" or "protocol." Currently the framework contribution (Contribution 1) is the weakest of the five listed contributions.

**W2 (Major): No hyperparameter tuning is not a strength — it's a limitation dressed up as a feature.**
The paper frames "default hyperparameters" as enhancing reproducibility. In reality, this means the models are likely underperforming, and the comparison is between under-tuned models. A 0.850 AUC with defaults is decent but not impressive for tabular data with 11 features. With proper tuning (e.g., Optuna/Bayesian optimization + nested CV), performance could be significantly higher. At minimum:

- **Required:** Acknowledge explicitly that this is a limitation rather than a design choice. Add a sentence noting that tuned models might achieve higher AUC. Consider adding at least one tuned model as a sensitivity analysis.

**W3 (Medium): No neural baselines.**
The paper discusses deep learning in the related work (§II-A) and dismisses it citing interpretability and sample size concerns. However, with 825 observations and 11 features, simple MLPs or TabNet could be trained and would provide a useful comparison point. The dismissal feels like a rationalization for not running the experiments.

- **Required:** Add at least one neural baseline (MLP, TabNet, or FT-Transformer) OR provide a quantitative argument for why n=825 is insufficient (e.g., learning curves showing overfitting).

**W4 (Medium): SHAP is applied to GB, not to the best model (RF).**
Section V-B states "Fig. 1 presents mean absolute SHAP values for the Gradient Boosting model." But RF is the best-performing model (0.850 vs 0.843). Why not SHAP on RF? If both were computed, show both and discuss convergence. If only GB was computed, justify the choice.

- **Required:** Either (a) show SHAP for RF (best model) or (b) explain why GB was chosen and show that SHAP rankings are robust across models.

**W5 (Minor): The XAI "framing" feels bolted on.**
The paper's core contribution is really the hospital financial distress analysis with good methodology. The "explainable ML framework" framing feels like a positioning strategy rather than a genuine XAI contribution. The XAI component is essentially "we ran SHAP" — which is standard practice in 2024+ applied ML. The paper doesn't advance XAI methodology itself.

- **Suggested:** Be more honest about the contribution being methodological best practices for ML on organizational panel data (Group K-Fold, SHAP+LR reconciliation, counterfactual construction) rather than claiming a novel XAI framework. Alternatively, add genuine XAI novelty (e.g., compositional SHAP corrections, causal SHAP, custom explanation methods).

**W6 (Minor): Counterfactual analysis is accounting, not ML.**
The counterfactual in Eq.(1) is simple subtraction of donation revenue changes — no ML model is involved. Calling this "the framework's utility for counterfactual analysis" overstates the ML contribution. This is standard accounting decomposition.

- **Suggested:** Reframe as a complementary domain analysis rather than a framework capability.

**W7 (Minor): Missing recent baselines.**
No comparison with CatBoost, LightGBM, TabPFN, or FT-Transformer — all of which are standard baselines for tabular classification in 2024+.

- **Suggested:** Add CatBoost and LightGBM at minimum.

### Minor Issues
- Line 507: "Random Forest (0.831)" is clearly wrong — should be some other model or deleted.
- Lines 509-510: Duplicate statement about LR being outperformed.
- The `ribeiro2016why` bib entry lists journal as "Proceedings of the 22nd ACM SIGKDD..." — this should be `booktitle` for a conference paper, not `journal`.

### Questions for Authors
1. Was the GitHub repository checked for completeness? Is the code runnable?
2. What is the standard deviation of AUC across the 5 Group K-Fold folds?
3. Have you tested whether removing the `year` feature significantly degrades performance?

---

## Reviewer 2 — Healthcare Finance Expert

**Recommendation: Minor Revision**

### Summary
The paper applies ML methods to predict financial distress (net income < 0) among 165 Korean hospitals from 2019-2023, leveraging KHIDI disclosure data. The counterfactual subsidy analysis and econometric validation provide useful domain insights.

### Strengths

1. **Excellent dataset.** The balanced panel of 165 hospitals over 5 years with 236 financial line items is a high-quality dataset. Using mandatory public disclosures ensures data reliability and replicability.

2. **COVID-19 natural experiment is well-exploited.** The pandemic subsidy injection/withdrawal creates a genuine exogenous shock that is well-suited for studying distress dynamics. The 35.2%→69.1% shift is dramatic and well-documented.

3. **Counterfactual analysis is the most valuable contribution.** The 57.5 pp masking effect in 2021 is a striking finding. The concept of "transfer masking" — where subsidies suppress observed distress while structural problems worsen — is genuinely important for healthcare policy.

4. **Subgroup convergence finding is novel.** The loss of hospital-type discriminative power (χ² p: 0.0004 → 0.3265) as distress becomes systemic is an interesting empirical finding with practical implications.

5. **Triangulation between ML and econometrics is methodologically strong.** Panel FE confirming SHAP-identified features is a rigorous approach rarely seen in applied ML papers.

### Weaknesses and Required Revisions

**W1 (Major): The distress definition is too simplistic.**
Using net income < 0 as a binary distress indicator is crude. A hospital with NI = -1 KRW and one with NI = -100 billion KRW are treated identically. More importantly:
- Hospitals can run deficits for years without genuine distress (reserves, endowments, government backing).
- A single year of deficit does not constitute "distress" in any clinical sense of organizational health.
- The 69.1% "distress rate" in 2023 means 2/3 of major Korean hospitals are "distressed" — this is implausible as genuine organizational distress and really just reflects that most hospitals had a bad year.

- **Required:** (a) Rename from "distress" to "deficit" throughout, as that's what you're actually predicting, OR (b) justify why a single-year deficit constitutes "distress" with healthcare finance literature, OR (c) use a multi-year or severity-weighted distress definition.

**W2 (Major): Donation revenue ≠ COVID subsidies.**
The paper uses "donation revenue" (기부금수익) as a proxy for COVID subsidies. This is problematic:
- Donation revenue includes non-government donations (charitable gifts, endowment income).
- Some COVID subsidies may be recorded under other accounting lines (e.g., government grants, insurance adjustments).
- The KHIDI disclosure format may have separate line items for government subsidies vs. private donations.

The counterfactual analysis depends entirely on this proxy being accurate. If donation revenue is a noisy proxy, the 57.5 pp masking effect is unreliable.

- **Required:** Validate the donation revenue proxy. What fraction is actually COVID subsidies? Are there other subsidy channels? Discuss the measurement error.

**W3 (Medium): Missing operational features.**
The paper uses only financial statement data, ignoring operational metrics that are available in KHIDI disclosures:
- Bed occupancy rates (directly predict revenue capacity)
- Average length of stay
- Outpatient/inpatient volume ratio
- Case mix index (if available)
- Staff-to-bed ratios

These operational features are likely stronger predictors of financial distress than financial ratios alone (which are partly tautological — cost ratios predict deficit because deficit = revenue - costs).

- **Required:** Discuss why operational features were excluded. If data limitations, state so explicitly. Consider at least bed occupancy as an additional feature.

**W4 (Medium): Selection bias from balanced panel requirement.**
Requiring hospitals to report all 5 years (2019-2023) creates survivorship bias: hospitals that closed or merged during this period are excluded. These are precisely the most distressed hospitals, so the analysis underestimates true distress severity.

- **Required:** Report how many hospitals were excluded for incomplete data and discuss the direction of bias.

**W5 (Minor): Korean-specific context needs more explanation.**
For an international audience:
- What is the fee schedule mechanism? (NHI reimbursement rates)
- Why can't hospitals raise prices? (regulated market)
- What are "medical corporations" vs. other establishment types?
- What drove the specific cost increases (mandatory staffing ratios, minimum wage)?

- **Suggested:** Add a brief paragraph in §IV-A explaining the Korean hospital reimbursement system for international readers.

**W6 (Minor): Article 62 citation needed.**
The paper cites "Article 62 of the Korean Medical Service Act" but doesn't provide a formal citation or URL for the legal text.

### Questions for Authors
1. What fraction of "donation revenue" in 2020-2022 was actually COVID-related government subsidies?
2. How many hospitals were excluded from the balanced panel, and what were their distress rates?
3. Have any of the 165 hospitals actually closed or been absorbed since 2023?

---

## Reviewer 3 — IEEE Access Editor (Scope, Format, Presentation)

**Recommendation: Minor Revision**

### Summary
The paper presents ML methods for predicting hospital financial distress with SHAP-based interpretation. It is well-written, well-structured, and follows IEEE Access formatting conventions.

### Scope Assessment
**Verdict: In scope, but borderline.**

IEEE Access is a multidisciplinary journal, and this paper sits at the intersection of ML and healthcare finance. The primary contribution should be technical/methodological (ML/XAI) rather than purely domain-specific (hospital finance). The paper currently straddles this line — the methodology is sound but not deeply novel, while the domain application is thorough but more suited to a healthcare or finance journal.

**The XAI framing saves it:** Without the explainability angle, this would be a straightforward applied ML paper better suited to a domain journal. The SHAP analysis, variance-vs-effect size reconciliation, and framework formalization push it into IEEE Access territory. However, the XAI contribution needs to be genuinely technical rather than "we ran SHAP."

### Format Compliance

| Item | Status |
|---|---|
| Document class `ieeeaccess` | ✅ |
| `\EOD` present | ✅ |
| `\markboth` correct | ✅ |
| `\IEEEPARstart` | ✅ |
| `\IEEEkeywords` | ✅ |
| Author bios with photos | ✅ |
| Section numbering | ✅ |
| References in IEEE style | ✅ |
| Data availability statement | ✅ |
| COI declaration | ✅ |
| Funding statement | ✅ |
| AI use declaration | ✅ |
| Author contributions | ✅ |
| ORCID for all authors | ❌ Sun's ORCID missing |

### Required Revisions

**R1 (Medium): Sun's ORCID must be added.**
IEEE Access requires ORCID for all authors. The TODO comment is still in the source. This is a hard requirement — the paper will not be published without it.

- **Required:** Add Sun's ORCID before submission.

**R2 (Medium): chen2023explainable reference needs verification.**
This reference ("Huimin Chen et al., Explainable Machine Learning in Finance: A Review, IEEE Access, vol. 11, pp. 106556-106574, 2023") could not be independently verified. IEEE Access requires all references to be verifiable. Using "and others" as co-author is also improper — list all authors or use "et al." correctly in the bib entry.

- **Required:** Verify this reference exists or replace it. Fix the author field.

**R3 (Minor): Overfull hbox warnings.**
25 overfull hbox warnings (505pt) in the log. While these are likely from `table*` environments and may render correctly, please verify the PDF output and adjust table widths if needed.

**R4 (Minor): Author bio completeness.**
Kim's bio lists specific degrees and dates. Sun's bio is less specific ("received the B.B.A. degree, the M.S. degree in science, and the Ph.D. degree in business administration from Sungkyunkwan University"). If possible, add year ranges for Sun's degrees for consistency.

**R5 (Minor): GitHub repo accessibility.**
The paper cites `https://github.com/yjkim0123/hospital-financial-crisis`. Please ensure the repository is public and contains:
- Complete analysis code
- Data preprocessing scripts
- Instructions for obtaining raw data from KHIDI
- Requirements file with exact library versions

### Presentation Quality
The paper is well-written with clear structure. The English is fluent and precise. Tables are well-formatted. Figures are referenced appropriately.

**Minor language issues:**
- "XML framework" abbreviation is confusing — XML universally means "eXtensible Markup Language." Consider using "XML-FD" (Explainable ML for Financial Distress) or simply "the proposed framework."
- The abstract is 233 words — within IEEE Access limits but dense. Consider whether it could be tightened.

### Questions for Authors
1. Is the GitHub repository currently public and populated?
2. Can you confirm Sun's ORCID?
3. What is the total page count of the compiled PDF?

---

## CONSOLIDATED SCORE SUMMARY

| Reviewer | Score | Rationale |
|---|---|---|
| R1 (ML/XAI) | **Minor Revision** | Sound methodology but framework claim overclaimed; missing neural baselines; SHAP on wrong model |
| R2 (Healthcare Finance) | **Minor Revision** | Excellent data and analysis; distress definition too simplistic; donation revenue proxy unvalidated |
| R3 (IEEE Access Editor) | **Minor Revision** | In scope; format mostly compliant; Sun's ORCID mandatory; verify chen2023 reference |

### Overall: **Minor Revision**

---

## PRIORITY REVISION LIST (Ranked)

### Must-Fix Before Resubmission
1. **Fix line 507 bug** — "Random Forest (0.831)" is wrong (→ delete or fix)
2. **Fix lines 509-510** — remove duplicate LR outperformance sentence
3. **Add Sun's ORCID** — hard IEEE requirement
4. **Verify or replace chen2023explainable** — reference may not exist
5. **Justify or rename "distress" → "deficit"** — the 69.1% rate makes "distress" implausible
6. **Discuss donation revenue proxy validity** — critical for counterfactual analysis

### Should-Fix (Strengthens Paper)
7. **Show SHAP for RF** (best model) or justify using GB
8. **Add at least one neural baseline** or learning curve argument
9. **Soften "framework" claims** — methodology/protocol is more accurate
10. **Discuss survivorship bias** — how many hospitals excluded from balanced panel?
11. **Add Korean hospital system context** for international readers
12. **Rename "XML" abbreviation** to avoid confusion with eXtensible Markup Language

### Nice-to-Have
13. Add CatBoost/LightGBM baselines
14. Report fold-level AUC standard deviations
15. Test model with/without `year` feature
16. Add operational features discussion
17. Provide cross-validation AUC confidence intervals

---

## XAI FRAMING ASSESSMENT

**Question: Does the XAI reframing convince, or does this still read like a healthcare paper?**

**Verdict: 60% convincing. It reads like a healthcare paper with an XAI wrapper.**

The paper's genuine strengths are domain-specific: the dataset, the COVID natural experiment, the counterfactual analysis, the subgroup convergence finding. These are healthcare finance contributions.

The XAI contributions are:
1. **Group K-Fold for panel data** — useful but not novel (it's a known technique)
2. **SHAP analysis** — standard practice since ~2020
3. **Variance-vs-effect size reconciliation** — this IS genuinely novel and insightful
4. **"Framework" architecture** — standard ML pipeline relabeled

The paper would be **stronger** if it:
- Leaned into the variance-vs-effect size contribution as the primary XAI insight
- Added actual XAI novelty (compositional SHAP corrections for ratio features, causal attribution, interactive explanation tools)
- Released a software framework rather than just claiming one exists
- Compared multiple XAI methods (SHAP vs LIME vs attention) rather than only using SHAP

**Bottom line:** The paper is a solid applied ML paper with good domain work. The XAI framing is adequate for IEEE Access but wouldn't convince a CIKM/AAAI/NeurIPS reviewer. For IEEE Access, it should pass after minor revisions.
