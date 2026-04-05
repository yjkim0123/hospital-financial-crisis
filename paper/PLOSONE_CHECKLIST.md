# PLOS ONE Submission Checklist + Strict Reviewer Simulation

**Paper**: Revenue Growth, Profit Collapse: The Post-Subsidy Financial Crisis in Korean Hospitals (2019–2023)
**Authors**: Yongjun Kim & Eun Jung Sun
**Target**: PLOS ONE (IF 3.7, APC $1,805)
**Date**: 2026-03-18

---

## PLOS ONE FORMAT CHECKLIST

| # | Item | Status |
|---|---|---|
| 1 | Title — descriptive, no abbreviations | ✅ |
| 2 | Abstract — structured, <300 words | ✅ (~250 words) |
| 3 | Keywords | ✅ 10 keywords |
| 4 | Introduction | ✅ |
| 5 | Methods — reproducible detail | ✅ |
| 6 | Results | ✅ |
| 7 | Discussion | ✅ |
| 8 | Data Availability Statement | ✅ (KHIDI HASPA portal) |
| 9 | Author Contributions (CRediT) | ✅ |
| 10 | Competing Interests | ✅ "no competing interests" |
| 11 | Funding Statement | ✅ |
| 12 | Ethics Statement | ✅ (publicly available data, no IRB needed) |
| 13 | Acknowledgments | ✅ |
| 14 | References | ✅ 36 refs |
| 15 | Figures (5) | ✅ |
| 16 | Tables (6+) | ✅ |
| 17 | No author blinding needed | ✅ (PLOS ONE is single-blind) |

**Format verdict: ✅ ALL PASS**

---

## STRICT REVIEWER SIMULATION

### Reviewer 1 (Health Economics / Hospital Finance Expert)

**Overall**: Minor Revision

**Strengths**:
- S1: Comprehensive balanced panel (165 hospitals × 5 years = 825 obs) is methodologically sound
- S2: "Subsidy Illusion" concept is novel and policy-relevant
- S3: Multiple analytical methods (descriptive, panel FE, ITS, ML) provide triangulation
- S4: Data is publicly available, enhancing reproducibility

**Concerns**:

🟡 **R1-1 (Minor): Limited pre-intervention period for ITS**
The paper acknowledges only 1 year (2019) of pre-intervention data for ITS analysis. While this is noted as a limitation, it significantly weakens the ITS results. The 28.9pp estimate should be interpreted more cautiously.
→ **Already addressed in paper** (limitation section mentions this)

🟡 **R1-2 (Minor): Selection bias in hospital sample**
350 → 165 balanced panel means 53% of hospitals dropped. Were dropped hospitals systematically different (e.g., smaller/rural hospitals that closed)?
→ **Suggestion**: Add a brief comparison of included vs. excluded hospitals if data permits.

🟡 **R1-3 (Minor): Causality claims**
The paper uses "causal" language in places but the design is observational. Panel FE controls for time-invariant confounders but not time-varying ones. Recommend softening causal language.

🔴 **R1-4 (Major): PLOS ONE specific — "Advancing the field"**
PLOS ONE requires that papers present results that advance understanding. The core finding (hospitals struggled financially post-COVID) is well-known globally. The Korea-specific angle and "Subsidy Illusion" concept need to be more clearly framed as advancing knowledge beyond what is already known.
→ **Recommendation**: Strengthen the Introduction to clarify what is NEW beyond "hospitals lost money during COVID"

### Reviewer 2 (Machine Learning / Data Science Expert)

**Overall**: Minor Revision

**Strengths**:
- S1: ML component (GBM with AUC=0.861) is solid
- S2: SHAP analysis provides interpretable feature importance
- S3: Good comparison of multiple ML models

**Concerns**:

🟡 **R2-1 (Minor): ML contribution is supportive, not primary**
The ML analysis (Section IV.E) feels like an add-on rather than a core contribution. AUC=0.861 is decent but not exceptional. For PLOS ONE this is fine, but the ML framing should be secondary to the health policy analysis.

🟡 **R2-2 (Minor): Cross-validation details**
Is the ML evaluation done with proper time-aware splitting? Panel data has temporal structure — random train/test split could leak future information.
→ **Check**: Verify that CV strategy respects temporal ordering.

🟡 **R2-3 (Minor): Feature engineering transparency**
How many features total? Are all features listed in the paper? Any feature selection performed?

### Reviewer 3 (Methodology / Statistics Expert)

**Overall**: Minor Revision

🟡 **R3-1 (Minor): McNemar test appropriateness**
McNemar test is used to compare deficit rates between 2019 and 2023. This is appropriate for paired binary data, but are the same hospitals compared? If some hospitals entered/exited, the pairing is broken.
→ **Already addressed**: Balanced panel ensures same hospitals.

🟡 **R3-2 (Minor): Multiple testing correction**
Multiple statistical tests are performed (McNemar, Wilcoxon, Kruskal-Wallis, panel FE, ITS). No correction for multiple comparisons is applied.
→ **Suggestion**: Acknowledge this limitation or apply Bonferroni/FDR correction.

🟡 **R3-3 (Minor): 49 pages is long for PLOS ONE**
PLOS ONE doesn't have strict page limits, but 49 pages (double-spaced) is quite long. Consider whether any content could move to Supporting Information.

---

## SUMMARY OF ISSUES

| Severity | Count | Key Issues |
|---|---|---|
| 🔴 Major | 1 | R1-4: Novelty framing for PLOS ONE |
| 🟡 Minor | 8 | Pre-intervention ITS, selection bias, causality language, ML secondary, CV details, feature transparency, multiple testing, paper length |
| ✅ Clean | All format requirements pass |

## RECOMMENDED FIXES BEFORE SUBMISSION

### Must Fix (1):
1. **R1-4**: Add 2-3 sentences in Introduction emphasizing what is NEW:
   - First study with post-subsidy (2022-2023) data
   - "Subsidy Illusion" as a novel conceptual contribution
   - Quantification of structural vs. temporary cost pressures

### Nice to Fix (3):
2. **R3-2**: Add sentence acknowledging multiple testing
3. **R2-1**: Reframe ML as "complementary predictive analysis" not a main contribution
4. **R1-3**: Soften causal language where applicable

### Already OK:
- Previous Major issues (M1 reference) already fixed ✅
- Minor issues (m1 ITS arithmetic, m2 minimum wage) already fixed ✅
- All PLOS ONE format requirements met ✅
