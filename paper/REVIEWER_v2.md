# REVIEWER SIMULATION v2

**Paper:** "An Explainable Machine Learning Framework for Organizational Financial Distress Detection: Evidence from Korean Hospital Panel Data"  
**Authors:** Yongjun Kim, Eun Jung Sun  
**Target Journal:** IEEE Access  
**Review Date:** 2026-04-02  

---

## Reviewer 1 (R1): ML/XAI Expert

**Expertise:** Machine learning, ensemble methods, explainable AI, SHAP, model evaluation  
**Confidence:** High

### Score: 6/10

### Strengths

1. **Entity-level cross-validation design is methodologically sound.** The use of hospital-level Group K-Fold (Section IV-D) to prevent within-entity data leakage in panel data is a best practice that many ML-for-finance papers overlook. The quantification of the leakage gap (ΔAUC between random CV and Group K-Fold) adds concrete evidence for why this matters. This alone makes a useful methodological contribution.

2. **Variance-vs-effect size reconciliation between SHAP and logistic regression is insightful.** The analysis in Section V-B-3 explaining *why* subsidy_ratio ranks 7th in SHAP but 1st in logistic regression (low variance suppresses global SHAP importance despite strong per-unit effect) is a genuinely useful methodological insight that other practitioners can apply. This goes beyond typical "here are the SHAP values" reporting.

3. **Multi-protocol evaluation provides honest performance assessment.** Reporting three evaluation protocols (Group K-Fold, temporal, random CV) with progressively stricter conditions (Section V-A) is commendable. The AUC degradation from 0.850 → 0.780 under temporal validation is honestly reported and informative about real-world deployment expectations.

### Weaknesses

1. **🔴 SHAP analysis is performed on Gradient Boosting, not the best-performing model (Random Forest).** Section V-B explicitly states "Fig. 1 presents mean absolute SHAP values for the Gradient Boosting model," yet Section V-A establishes Random Forest as the best model (AUC = 0.850 vs. GB's 0.843). There is no justification for why SHAP was computed on a suboptimal model. This undermines the interpretability narrative — readers expect SHAP analysis of the model they would actually deploy. If there is a technical reason (e.g., TreeSHAP instability with RF), it must be stated. If not, the SHAP analysis should be recomputed on Random Forest, or at minimum, results for both models should be presented to demonstrate consistency of feature rankings.

2. **🔴 No hyperparameter tuning is a weakness, not a strength.** Section IV-C states "Hyperparameters are fixed at defaults (no grid search) to maximize reproducibility and minimize overfitting." While the authors frame this positively, it is methodologically weak for a paper claiming to propose a "framework." Using defaults means the comparison is between *default configurations* of models, not between models' *best achievable performance*. At minimum, a modest grid search with nested cross-validation (inner loop for tuning, outer loop for evaluation) should be reported. The overfitting concern is valid but can be addressed with proper nested CV. Even a sensitivity analysis showing performance across a range of key hyperparameters (n_estimators, max_depth, learning_rate) would substantially strengthen the paper.

3. **🟡 The "framework" novelty claim is overstated.** Each component — ratio-based feature engineering, ensemble model comparison, SHAP interpretation, Group K-Fold CV — is individually well-established. The paper's contribution is the *combination and application*, not novel algorithmic development. Section III presents the four stages as if they constitute a novel architecture, but the stages are essentially standard ML pipeline steps. The paper would be more honest (and still publishable) if it positioned itself as "a systematic application and evaluation methodology" rather than "a framework." The generalizability claim (Section VI-B) that "only Stage 1 requires adaptation" is also unfalsified — no second domain is actually tested.

### Questions

1. **Why was SHAP computed on Gradient Boosting instead of Random Forest?** If the SHAP rankings differ between models, this would undermine the interpretation. Can you provide SHAP results for Random Forest and demonstrate ranking consistency?

2. **How sensitive are the results to feature set composition?** You engineer 11 features from 236 line items but provide no ablation study. What happens if you use only the top-5 SHAP features? What if you include additional financial ratios (current ratio, operating cash flow ratio)? A feature ablation table would clarify whether the 11-feature set is near-optimal or arbitrary.

### Verdict: **Minor Revision**

The paper is methodologically competent and makes useful contributions (Group K-Fold for panel data, SHAP-LR reconciliation), but the SHAP-on-wrong-model issue must be fixed, and the framework novelty claims should be tempered. With these revisions plus a basic ablation study, the paper meets the IEEE Access threshold.

---

## Reviewer 2 (R2): Healthcare Finance / Domain Expert

**Expertise:** Hospital financial management, healthcare policy, accounting, Korean healthcare system  
**Confidence:** High

### Score: 5/10

### Strengths

1. **Excellent use of a real, policy-relevant dataset.** The KHIDI/HASPA mandatory disclosure data (236 line items per hospital-year, 165 hospitals, 5 years) is a rich and underutilized resource. The balanced panel construction ensuring the same 165 hospitals across all years eliminates compositional bias and enables clean temporal comparisons. The 2019–2023 period captures a genuine natural experiment (COVID subsidies → withdrawal), which is ideal for this type of analysis.

2. **The counterfactual "transfer masking" analysis (Section V-C) has genuine policy value.** The finding that the 2021 observed distress rate of 26.1% masked a counterfactual rate of 83.6% (57.5 pp gap) is a striking and policy-relevant result. The concept of "transfer masking" — where temporary subsidies suppress observed distress while structural deterioration continues — is well-articulated and applies broadly beyond hospitals (municipalities, state-owned enterprises, etc.). This is arguably the paper's strongest contribution.

3. **Econometric triangulation strengthens the ML findings.** The panel fixed effects regressions (Section V-E) confirm that SHAP-identified features (material_ratio, subsidy_ratio) are also statistically significant in causal-inference-oriented models. The mediation analysis (Model 3a vs. 3b showing coefficient attenuation from +0.289 to +0.136) adds depth. This multi-method approach exceeds what most ML papers provide.

### Weaknesses

1. **🔴 The distress definition (net income < 0) is overly simplistic and domain-inappropriate.** Financial distress in healthcare is a multidimensional concept. A hospital with net income of −$1 is classified identically to one with net income of −$100M. More importantly, many hospitals operate with thin negative margins strategically (e.g., public hospitals with guaranteed government backing). The definition ignores: (a) liquidity risk (can the hospital meet short-term obligations?), (b) persistent vs. transient deficits (a single-year deficit is different from three consecutive years), (c) the magnitude of the deficit relative to assets or revenue, and (d) operating vs. net income (non-operating items can distort). Given 236 available line items, a composite distress indicator (e.g., combining operating margin, current ratio, and days cash on hand) would be far more meaningful. The authors should at minimum test sensitivity to alternative definitions (e.g., operating deficit, two-consecutive-year deficit, deficit exceeding 5% of revenue).

2. **🔴 Only 11 features from 236 available line items — feature selection is insufficiently justified.** Section IV-B states features are "pre-specified based on domain knowledge" but provides no systematic rationale for why these 11 were chosen over alternatives. With 236 line items available, obvious candidates are missing: current ratio (liquidity), operating cash flow ratio (cash generation), patient revenue per bed (efficiency), receivables turnover (collection efficiency), capital expenditure ratio (investment), and case-mix index or outpatient share (service complexity). The absence of any liquidity measure is particularly concerning — many hospital closures are precipitated by cash flow crises, not income statement deficits. The paper would benefit from either: (a) a data-driven feature selection step (e.g., mutual information, Boruta) followed by domain expert review, or (b) a detailed justification table explaining why each of the 236 items was included or excluded.

3. **🟡 Survivorship bias is acknowledged but unquantified.** Section VI-D acknowledges that "the balanced panel requirement may introduce survivorship bias by excluding hospitals that closed during the study period," but makes no attempt to quantify this bias. How many hospitals reported in 2019 but not in 2023? If 20+ hospitals dropped out (likely, given a sector-wide crisis), the analysis systematically excludes the most distressed cases, biasing model performance estimates upward and distress rate estimates downward. An attrition analysis (how many hospitals were excluded and what were their characteristics) should be provided. At minimum, an unbalanced panel sensitivity analysis would address this.

### Questions

1. **Have you considered alternative distress definitions?** Specifically, how do results change if you use (a) operating income < 0 (excluding non-operating items), (b) two-consecutive-year deficit, or (c) a composite indicator combining margin and liquidity? The current binary definition may capture accounting noise rather than genuine distress.

2. **Why are no liquidity or cash flow features included despite having 236 line items available?** Hospital financial crises are frequently cash-flow-driven. The KHIDI data presumably includes balance sheet items sufficient to compute current ratio, quick ratio, and days cash on hand. Were these considered and rejected? If so, why?

### Verdict: **Major Revision**

The paper addresses an important domain problem with a good dataset, but the oversimplified distress definition and narrow feature set undermine domain validity. The ML methodology is adequate but cannot compensate for questionable target variable construction. Major revisions needed: (1) test alternative distress definitions, (2) expand or systematically justify the feature set, (3) quantify survivorship bias. The counterfactual analysis is strong and should be retained.

---

## Reviewer 3 (R3): IEEE Access Editor / Format & Scope

**Expertise:** IEEE Access editorial standards, paper structure, reference quality, scope assessment  
**Confidence:** High

### Score: 6.5/10

### Strengths

1. **The paper is well-organized and clearly written.** The four-stage framework provides a clean narrative structure. The progression from framework design (Section III) → experimental setup (Section IV) → results (Section V) → discussion (Section VI) is logical. Technical writing quality is above average for IEEE Access submissions — equations are properly numbered, tables are well-formatted with threeparttable notes, and figures are referenced correctly.

2. **Comprehensive declarations section meets IEEE Access requirements.** All mandatory sections are present: Conflict of Interest, Funding, Data Availability, AI Use Declaration, Author Contributions (CRediT format), and Acknowledgment. The Data Availability statement includes both the data source URL and the GitHub repository, which is exemplary.

3. **Statistical rigor is above average.** Every quantitative claim is accompanied by appropriate statistical tests with p-values (McNemar, Wilcoxon, DeLong, chi-square, Kruskal-Wallis, clustered standard errors). The DeLong test for ROC curve comparisons (Section V-A) is particularly commendable — most ML papers simply report point estimates without significance testing.

### Weaknesses

1. **🔴 The "XML" acronym is problematic.** The paper introduces "Explainable Machine Learning (XML)" as a key term (Sections I, III, and throughout). "XML" is universally recognized as "eXtensible Markup Language" in computing, and IEEE Access is a computing journal. This will confuse readers and create indexing issues. The acronym should be changed to "XML-FD" (Explainable ML for Financial Distress), "EML," or simply spelled out each time. Alternatively, the widely-accepted "XAI" (Explainable AI) could be used with appropriate scope qualification.

2. **🟡 Numerical inconsistency in ΔAUC calculation undermines credibility.** Two locations in the manuscript report the AUC gap between Group K-Fold and random CV:
   - Section V-A: "AUC drops from 0.860 (random CV) to 0.850 (Group K-Fold): ΔAUC = −0.010 (1.2\%)"
   - Section VI-A-1: "The 0.010 AUC gap between random CV (0.860) and Group K-Fold (0.850)... While modest here (2.0%)"
   
   **The percentage is inconsistent: 1.2% in Section V-A vs. 2.0% in Section VI-A-1.** 0.010/0.860 = 1.16% ≈ 1.2%, so 2.0% is incorrect. Additionally, the checklist identified a related issue where an earlier draft mixed models (RF Group K-Fold = 0.850 vs. GB Random CV = 0.857). While the current text uses RF consistently (0.860 → 0.850), the 2.0% figure in the Discussion appears to be a remnant from the old calculation. This must be corrected — numerical inconsistencies in published papers damage author credibility.

3. **🟡 Sun's ORCID is missing (TODO comment in source).** Line 39 contains `% TODO: Add Sun's ORCID here if available`. IEEE Access requires ORCID for all authors when available. The corresponding author's ORCID must be added before submission. Leaving TODO comments in submitted LaTeX source is unprofessional and may be flagged by reviewers who inspect the source.

### Additional Format/Style Notes

| Item | Status | Note |
|------|--------|------|
| `\documentclass{ieeeaccess}` | ✅ | Correct template |
| `\IEEEPARstart` | ✅ | Proper drop cap |
| `\EOD` | ✅ | End-of-document marker |
| `\markboth` | ✅ | Running headers |
| `\IEEEkeywords` | ✅ | 8 keywords (acceptable) |
| `\IEEEbiography` | ✅ | Both authors with photos |
| Paper length | ⚠️ | Estimated 13–14 pages — within IEEE Access limits but on the longer side. The ITS section (Table VII, Section V-E-1) could be moved to supplementary if space is needed. |
| References | ⚠️ | 34 references — adequate but light for this scope. Consider adding 5–10 more recent XAI-in-finance works (2023–2025). `chen2023explainable` has `publisher={IEEE}` but is actually Springer (Artificial Intelligence Review). |
| GitHub repo | ⚠️ | Claimed at `github.com/yjkim0123/hospital-financial-crisis` — verify it is public and contains documented code before submission. |

### Questions

1. **Can you confirm the GitHub repository is public and contains reproducible code?** IEEE Access emphasizes reproducibility, and a broken or empty repository link would be problematic during review.

2. **Would you consider renaming "XML" to avoid confusion with eXtensible Markup Language?** This is a minor change that would significantly improve readability for the computing audience of IEEE Access.

### Verdict: **Minor Revision**

The paper is well-written, properly formatted for IEEE Access, and within scope ("multidisciplinary application of AI/ML"). The XML acronym and numerical inconsistency are easily fixable. With these corrections plus the ORCID addition, the paper meets IEEE Access formatting standards.

---

## Consensus Summary

### Score Distribution

| Reviewer | Score | Verdict |
|----------|-------|---------|
| R1 (ML/XAI) | 6/10 | Minor Revision |
| R2 (Healthcare/Finance) | 5/10 | Major Revision |
| R3 (IEEE Access Editor) | 6.5/10 | Minor Revision |
| **Average** | **5.8/10** | — |

### Consensus Verdict: **Major Revision**

Despite two Minor Revision recommendations, R2's concerns about the distress definition and feature set are substantive enough to warrant Major Revision. These are not cosmetic issues — they affect the validity of the target variable and feature space, which are foundational to all downstream results.

### Priority Action Items

#### 🔴 Must Fix (Before Resubmission)

| # | Issue | Reviewer | Section |
|---|-------|----------|---------|
| 1 | **SHAP analysis on GB instead of best model (RF)** — recompute on RF or justify | R1 | V-B |
| 2 | **Test alternative distress definitions** (operating deficit, consecutive deficit, composite) | R2 | IV-A |
| 3 | **Expand or systematically justify the 11-feature set** — address missing liquidity/cash flow features | R2 | IV-B |
| 4 | **Fix "XML" acronym** — rename to avoid eXtensible Markup Language confusion | R3 | Throughout |
| 5 | **Fix ΔAUC percentage inconsistency** (1.2% vs. 2.0%) | R3 | V-A, VI-A-1 |

#### 🟡 Should Fix (Strongly Recommended)

| # | Issue | Reviewer | Section |
|---|-------|----------|---------|
| 6 | **Add feature ablation study** — performance with top-5 features, with/without subsidy, etc. | R1 | IV-B, V |
| 7 | **Quantify survivorship bias** — how many hospitals dropped out and their characteristics | R2 | VI-D |
| 8 | **Add hyperparameter sensitivity analysis** — even a basic grid over key parameters | R1 | IV-C |
| 9 | **Add Sun's ORCID, remove TODO comment** | R3 | Author block |
| 10 | **Fix `chen2023explainable` bib entry** — publisher Springer (not IEEE), year 2024 | R3 | refs.bib |

#### 🟢 Nice to Have (For Final Polish)

| # | Issue | Reviewer | Section |
|---|-------|----------|---------|
| 11 | Temper "framework novelty" claims — position as systematic methodology | R1 | I, III |
| 12 | Add 5–10 more recent references (2023–2025 XAI/finance) | R3 | II |
| 13 | Unbalanced panel sensitivity analysis | R2 | IV-A |
| 14 | Compare SHAP with at least one other XAI method (LIME) | R1 | V-B |
| 15 | Verify GitHub repo is public with documented code | R3 | Conclusion |

### Overall Assessment

The paper addresses a genuine gap (ML for non-market organizational distress) with a well-executed experimental design. The Group K-Fold methodology, SHAP-LR reconciliation, and counterfactual transfer masking analysis are noteworthy contributions. However, the oversimplified distress definition (binary net income < 0), narrow feature set (11/236 without ablation), and SHAP-on-wrong-model issue prevent acceptance in the current form. A focused revision addressing the top-5 critical items would likely result in acceptance.

**Estimated revision effort:** 2–3 weeks for a thorough revision addressing all 🔴 and 🟡 items.
