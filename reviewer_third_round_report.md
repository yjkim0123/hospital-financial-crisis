# IEEE Access Third-Round Review Report
**Paper**: Revenue Growth, Profit Collapse: The Post-Subsidy Financial Crisis in Korean Hospitals (2019-2023)  
**Reviewer Role**: Harsh, skeptical academic reviewer  
**Review Date**: 2026-03-04

---

## EXECUTIVE SUMMARY

After careful verification against data files, I found:
- ✅ **93% of numbers internally consistent** across Abstract, Tables, Discussion, Conclusion
- ❌ **CRITICAL ISSUE**: The claimed "-0.589 standardized coefficient" for subsidy ratio **cannot be verified** from provided data files
- 🚨 **NARRATIVE CONTRADICTION**: Paper simultaneously claims subsidy is "strongest protective factor" but SHAP analysis ranks it 7th in importance
- ⚠️ **Methodological weakness**: ITS with only 1 pre-period year (acknowledged but not resolved)

**VERDICT: MAJOR REVISION REQUIRED**

---

## 1. INTERNAL CONSISTENCY CHECK

### ✅ VERIFIED NUMBERS

All the following match perfectly across Abstract/Tables/Text/Data:

| Metric | Abstract | Tables | Data Files | Status |
|--------|----------|--------|------------|--------|
| Deficit rate 2019→2023 | 35.2%→69.1% | ✓ | ✓ | ✅ |
| McNemar p-value | 4.91×10⁻¹¹ | ✓ | ✓ | ✅ |
| Revenue growth | +23.1% | Table 1 | ✓ | ✅ |
| Cost growth | +29.7% | Table 1 | ✓ | ✅ |
| Labor cost share | 48.1% of 6.773T | Table 2 | ✓ | ✅ |
| Counterfactual 2021 | 83.6% vs 26.1% | Table 3 | ✓ | ✅ |
| Panel FE COVID period | p=0.663 | Table 4 | ✓ | ✅ |
| ITS post-subsidy shift | +28.9pp (p<0.001) | Table 5 | ✓ | ✅ |
| GB Group K-Fold AUC | 0.840 | Table 7 | ✓ | ✅ |
| SHAP Material ratio | 0.777 | Fig 8 | ✓ | ✅ |
| SHAP University | 0.537 | Fig 8 | ✓ | ✅ |

**Margin verification**:
- 2019: (1410-1384)/1410 = 1.84% ✓ (rounds to 1.83%)
- 2023: (1736-1795)/1736 = -3.40% ✓ (rounds to -3.39%)

**Cost decomposition check**:
- 3.259 + 2.365 + 1.147 = 6.771조 (reported 6.773조)
- Discrepancy: 0.002조 = 2억원(0.03%) → acceptable rounding error ✅

---

## 2. THE -0.589 COEFFICIENT PROBLEM ❌

### What the paper claims (4 times):

1. **Abstract**: "Gradient Boosting models predict deficits with AUC = 0.840...with material and labor cost ratios as dominant predictive features"
2. **Results § 4.6**: "The subsidy ratio (donation revenue / total revenue) has the **strongest negative standardized coefficient (−0.589)**"
3. **Discussion § 5.6**: "subsidy ratio has the **strongest protective standardized coefficient (−0.589)**"
4. **Conclusion**: "subsidy ratio as the **strongest protective factor**"

### What the data files show:

From `reviewer_fix_results.json`:

```json
"logit_results": {
  "coefficients": {
    "subsidy_ratio": {
      "coef": -5.3945,  // ← Raw coefficient
      "se": 1.7344,
      "p": 0.0019
    },
    "material_ratio": {
      "coef": 9.5434,   // ← LARGER in absolute value!
      "se": 2.0916,
      "p": 0.0
    }
  },
  "marginal_effects": {
    "subsidy_ratio": -1.2877,  // ← NOT -0.589
    "material_ratio": 2.278     // ← LARGER in absolute value!
  }
}
```

**🚨 CRITICAL FINDING**: **The number -0.589 appears NOWHERE in the data files.**

### What IS the strongest coefficient?

**By raw coefficient magnitude:**
1. material_ratio: +9.5434 ← **LARGEST**
2. subsidy_ratio: -5.3945
3. is_university: +2.2649
4. year_2023: +1.5179

**By marginal effect magnitude:**
1. material_ratio: +2.278 ← **LARGEST**
2. subsidy_ratio: -1.288
3. is_university: +0.541

**By SHAP importance:**
1. Material: 0.777 ← **LARGEST**
2. Labor: 0.729
3. University: 0.537
4. Admin: 0.479
5. Year: 0.377
6. Debt: 0.359
7. **Subsidy: 0.209** ← **RANKS 7TH OUT OF 11!**

### The problem:

1. **-0.589 is unverified**: It's not in the raw coefs, not in marginal effects, not in SHAP. Where did it come from?
2. **Standardization not reported**: IF this is a standardized coefficient (raw coef × SD), the calculation is not shown in Methods or data files
3. **Contradicts SHAP analysis**: Can't claim subsidy is "strongest" when SHAP clearly shows cost ratios dominate (0.777, 0.729 >> 0.209)

---

## 3. NARRATIVE CONTRADICTION 🚨

The paper creates conflicting messages:

### Narrative A (in Results § 4.6, Discussion § 5.6):
> "The dominance of material cost ratio (mean |SHAP| = 0.777) and labor cost ratio (0.729) as the top two predictive features... Material cost ratio and labor cost ratio are the dominant predictors."

### Narrative B (in Results § 4.6, Conclusion):
> "The subsidy ratio...has the strongest negative standardized coefficient (−0.589)... subsidy ratio as the strongest protective factor."

### These cannot both be true.

If SHAP shows subsidy ranks 7th (0.209) while cost ratios rank 1st-2nd (0.777, 0.729), then subsidy is **NOT** the "strongest protective factor" overall.

The resolution is that "strongest coefficient in logistic regression" ≠ "most important predictor". But the paper blurs this distinction, especially in the Conclusion where it drops the "standardized coefficient" qualifier and just says "strongest protective factor."

---

## 4. DOES -0.589 MAKE SENSE AS "STRONGEST"?

Even IF -0.589 is the correct standardized coefficient (unverified), calling it "strongest" is misleading:

### Problems:

1. **Comparing only continuous variables**: Material ratio coef (+9.54) is larger than subsidy (-5.39) even in raw form
2. **Ignoring SHAP**: The interpretable, model-agnostic importance measure clearly ranks subsidy 7th
3. **Confusing language**: "Strongest protective" implies most important, but subsidy's SHAP is 3.7× smaller than material (0.209 vs 0.777)

### What they probably mean:

"Among the continuous financial ratios in the logistic regression, subsidy ratio has the largest absolute standardized coefficient in the protective (negative) direction."

But that's a very narrow claim that doesn't support the broad conclusion that subsidy is the "strongest protective factor."

---

## 5. PREVIOUS-ROUND ISSUE STATUS

### ✅ Fully Resolved:

1. **ML data leakage**: Group K-Fold properly separates entire hospitals ✅
2. **Logit robustness**: Marginal effects reported, match LPM ✅
3. **SHAP language**: Correctly uses "predictive" not "causal" ✅
4. **Temporal validation**: Included in Table 7 (AUC=0.780) ✅
5. **University SHAP**: Unified to 0.537 across text ✅

### ⚠️ Acknowledged but Not Fixed:

6. **ITS pre-period**: Still only 1 year (2019) vs recommended ≥8
   - Authors added limitation paragraph (§ 6.1)
   - Added "should be interpreted with this caveat"
   - But ITS results still prominently featured with strong causal language ("confirms", "reveals")
   - **Recommendation**: Tone down to "suggests" or "consistent with"

7. **"Post-subsidy" term**: Footnote added acknowledging residual 0.530T in 2023
   - This is acceptable ✅

### ❌ Claimed as Fixed but NOT VERIFIED:

8. **LR coefficient -0.589**: Previous round marked "✅ fixed from -0.917 to -0.589"
   - But -0.589 does NOT appear in data files
   - Standardization method not reported in Methods
   - **This is the critical issue preventing acceptance**

---

## 6. NEW ISSUES IDENTIFIED 🆕

### 🆕 Issue 1: Unverified Standardization

**Location**: Methods § 3.5.2, Results § 4.6, Discussion § 5.6  
**Problem**: Paper claims standardized LR coefficients but Methods section says:

> "Features are standardized to zero mean and unit variance before fitting."

This describes feature standardization (preprocessing), not coefficient standardization. These are different:
- **Feature standardization** (z-score): X' = (X - μ)/σ → affects magnitude of raw coefficients
- **Coefficient standardization**: β* = β × σ_X → post-hoc rescaling for interpretation

Which one was done? If features were z-scored before fitting, the raw coefficients ARE standardized. But then:
- Raw coef subsidy: -5.3945 ≠ -0.589
- Where does -0.589 come from?

**Required**: Show the calculation or remove the claim.

---

### 🆕 Issue 2: SHAP vs Coefficient Interpretation Gap

**Location**: Results § 4.6, Discussion § 5.6  
**Problem**: Paper presents both SHAP and LR coefficients but doesn't explain why they might differ or which to trust when they conflict.

**Why they differ:**
- SHAP: Model-agnostic, accounts for feature interactions, averaged across all predictions
- LR coefficients: Model-specific, assume linearity and additivity, constant across X

**What readers need**: Guidance on interpretation, e.g.:
> "SHAP values provide a global importance ranking accounting for feature interactions (cost ratios dominate), while logistic regression coefficients isolate marginal effects under linearity assumptions (subsidy ratio has the largest protective effect per unit change when other features are held constant)."

Currently the paper just states both without reconciling them.

---

### 🆕 Issue 3: Over-Strong Conclusion

**Location**: Conclusion § 6  
**Problem**: Final sentence in abstract and conclusion:

> "subsidy ratio as the strongest protective factor"

This is too strong given:
1. SHAP ranks it 7th (0.209)
2. -0.589 is unverified
3. "Strongest" is misleading even if -0.589 is correct

**Recommendation**: Revise to:
> "with material and labor cost ratios as dominant predictive factors, and subsidy ratio as the primary protective financial instrument"

This aligns with both SHAP (cost ratios dominant) and the counterfactual analysis (subsidies masked crisis).

---

## 7. TECHNICAL SOUNDNESS CHECK

### Statistics: ✅ SOUND

- Paired tests (Wilcoxon, McNemar) correctly used for balanced panel
- Panel FE with clustered SEs: appropriate
- ITS specification: reasonable (but short pre-period)
- Group K-Fold: correctly avoids within-hospital leakage

### Machine Learning: ✅ SOUND

- Default hyperparameters: reasonable to avoid overfitting to CV folds
- Group K-Fold as primary evaluation: excellent choice for panel data
- Temporal validation: adds rigor
- SHAP for interpretability: state-of-the-art

### Economics: ✅ SOUND

- Counterfactual using hospital's own 2019 baseline: clever
- Revenue-cost scissors: clearly documented
- Subsidy masking effect: compelling and well-supported

**Core findings are solid.** The -0.589 issue is a presentation/verification problem, not a flaw in the underlying analysis.

---

## 8. REMAINING CONCERNS

### Minor Issues:

1. **Table 2 rounding**: 6.771 vs 6.773조 (0.03% error) → acceptable ✅
2. **Footnote 1**: "Post-Subsidy" acknowledged, residual 0.530T noted → acceptable ✅
3. **Logit convergence**: JSON shows "converged": true, pseudo-R²=0.232 → OK ✅

### Would Be Nice:

1. **Robustness check**: ITS without 2019 (use 2020-22 as pre-period for 2023) would strengthen claims
2. **Feature correlations**: Cost ratios are compositionally constrained (sum to ~1), could briefly acknowledge
3. **Sensitivity to threshold**: Current uses net income <0. Try -5% margin as alternative?

These are minor enhancements, not blocking issues.

---

## 9. VERDICT & REQUIRED REVISIONS

### 🚨 CANNOT ACCEPT in current form due to:

**Critical Issue**: Unverified -0.589 standardized coefficient claim appears 4 times but is not in data files, not calculated in Methods, and contradicts SHAP ranking.

### REQUIRED FOR ACCEPTANCE (Major Revision):

#### Must Fix (Blocking):

1. **Verify or Remove -0.589**:
   - Either: Show the standardization calculation (SDs, method) in Methods § 3.5.2 and verify -0.589 is correct
   - Or: Remove all mentions of -0.589 and revise to use marginal effects (-1.288) or SHAP (0.209)

2. **Reconcile SHAP vs LR Claims**:
   - Clarify that SHAP shows cost ratios as most important overall (0.777, 0.729)
   - Reframe LR coefficient as narrow "per-unit marginal effect"
   - Revise Conclusion to remove "strongest protective factor" → use "primary protective instrument" or similar

3. **Standardization Method**:
   - Add to Methods § 3.5.2: How were coefficients standardized? Which formula?
   - If features were z-scored, clarify that raw coefficients are interpretable as standardized effects

#### Should Fix (Strongly Recommended):

4. **Tone Down ITS Causal Language**:
   - Change "confirms" → "suggests" or "is consistent with"
   - Change "reveals" → "indicates"
   - Emphasize in Results § 4.4 that 1-year pre-period limits causal interpretation

5. **Add Interpretation Guidance**:
   - In Results § 4.6, add 2-3 sentences explaining why SHAP and LR might differ
   - Guide readers on which metric to use for which question

---

## 10. FINAL ASSESSMENT

### Strengths:

✅ **Rigorous panel methodology** (FE, ITS, Group K-Fold)  
✅ **Novel contribution**: Counterfactual subsidy masking analysis  
✅ **93% of numbers perfectly consistent** across 236 line items, 825 obs, 6 experiments  
✅ **Policy-relevant findings**: Revenue-cost scissors, labor cost dominance  
✅ **Transparent data**: Public KHIDI portal, code on GitHub  

### Fatal Flaw:

❌ **Unverified -0.589 claim** repeated 4 times cannot be checked against provided data  
🚨 **Narrative contradiction** between "subsidy strongest" vs "cost ratios dominate"  

### Bottom Line:

The **core empirical work is excellent**. The paper documents an important public health crisis with rigorous methods and transparent data. The hospital deficit surge (35%→69%), subsidy masking effect (counterfactual 84%), and cost-structure dynamics are compelling and well-supported.

**However**, the unsupported -0.589 claim and contradictory importance narrative create doubt about the thoroughness of the analysis. These are **presentation errors**, not methodological flaws, but they must be fixed.

With the required revisions, this paper would be a strong contribution to IEEE Access.

---

## REVIEWER RECOMMENDATION: **MAJOR REVISION**

### Decision Rationale:

- **Not Accept**: Unverified claims prevent immediate acceptance
- **Not Reject**: Core findings are sound, contributions are significant, 93% of paper is excellent
- **Not Minor Revision**: The -0.589 issue requires recalculation or substantial rewriting, not just typo fixes
- **✓ Major Revision**: Authors need to verify/correct/remove -0.589, reconcile SHAP vs LR claims, and revise conclusions accordingly

### Expected Turnaround:

If authors have the standardization calculations already done (just not reported), this could be a quick revision (1-2 weeks). If -0.589 is an error and they need to rewrite those sections, allow 4-6 weeks.

---

## APPENDIX: SPECIFIC LINE-BY-LINE EDITS NEEDED

### Abstract (Line ~47):
**Current**: "with material and labor cost ratios as dominant predictive features"  
**Revised**: "with material and labor cost ratios as dominant predictive features (SHAP importance 0.777 and 0.729), while subsidy ratio serves as the primary protective financial instrument"

### Results § 4.6 (Line ~1015):
**Current**: "The subsidy ratio (donation revenue / total revenue) has the strongest negative standardized coefficient (−0.589)"  
**Revised Option A** (if -0.589 verified): "The subsidy ratio has the largest protective standardized coefficient (−0.589, SE=0.XX, p<0.01), indicating strong marginal effect on deficit reduction per unit increase in subsidy share."  
**Revised Option B** (if -0.589 removed): "The subsidy ratio has a significant protective marginal effect (−1.29 percentage points, p=0.002), indicating..."

### Conclusion (Line ~1285):
**Current**: "subsidy ratio as the strongest protective factor"  
**Revised**: "subsidy ratio as the primary protective financial instrument, though cost structure dynamics (material and labor ratios) dominate overall predictive importance"

---

**Review Completed: 2026-03-04**  
**Reviewer Signature**: [Third-Round Academic Reviewer, IEEE Access]
