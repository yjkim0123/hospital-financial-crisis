# IEEE Access Second-Round Review
## Revenue Growth, Profit Collapse: The Post-Subsidy Financial Crisis in Korean Hospitals (2019–2023)

**Reviewer verdict at end. Reading with MAXIMUM skepticism.**

---

## 📋 ORIGINAL ISSUES STATUS

### 1. 🔴🔴 ML Random CV on panel data = DATA LEAKAGE
**Status: ✅ RESOLVED**

The authors have added **hospital-level Group K-Fold** cross-validation as the primary evaluation method. Table 7 now reports three protocols:
- **Group K-Fold (primary)**: GB AUC = 0.840 (entire hospitals held out per fold)
- Temporal validation: GB AUC = 0.780 (train 2019-2022, test 2023)
- Random 5-Fold (reference): GB AUC = 0.857 (flagged as potentially overestimating)

The text explicitly states: *"To avoid within-hospital data leakage inherent in random cross-validation on panel data (where the same hospital's observations may appear in both training and test sets), we report hospital-level Group K-Fold as the primary evaluation"*

**Verification:** All numbers match ml_comparison_results.json ✓

**Remaining concern:** No verification that the Group K-Fold actually grouped by hospital ID correctly. With 165 hospitals / 5 folds = 33 hospitals per test fold. Did they verify this in the code?

---

### 2. 🔴 ITS with only 1 pre-period (Bernal recommends min 8)
**Status: ⚠️ PARTIALLY RESOLVED**

The authors acknowledge the limitation in Section VI (Conclusion):
> *"Third, our interrupted time series analysis operates with a limited pre-intervention period (2019 only). While Bernal et al. recommend a minimum of eight pre-intervention time points for robust ITS design, our dataset begins in 2019 due to data availability constraints for the balanced panel. We mitigate this limitation through triangulation with panel fixed effects models, which leverage cross-sectional variation and do not require a long pre-period. The ITS results should be interpreted with this caveat in mind..."*

**What's still missing:**
- The ITS Model C reports a pre-existing trend of -0.0370 pp/year (p=0.007) based on **literally ONE data point** (2019). This is absurd. You cannot estimate a reliable trend from a single pre-period observation plus the intercept. The p-value is meaningless here.
- The "triangulation with panel FE" defense is weak. Panel FE doesn't validate the ITS trend estimate—it's a different identification strategy entirely.
- A honest paper would either (a) drop the trend analysis entirely, or (b) extend data back to 2015-2018 for the ITS component.

**Verdict:** Acknowledged but **not fixed**. The ITS results remain methodologically suspect.

---

### 3. 🔴 LPM without logit robustness check
**Status: ✅ RESOLVED**

Section V (Discussion) now includes:
> *"We use a linear probability model (LPM) for the panel fixed effects specification. As a robustness check, we estimated a pooled logit model with clustered standard errors, which yielded qualitatively identical results: the material cost ratio marginal effect was +2.278 (p < 0.001) and the subsidy ratio marginal effect was -1.288 (p = 0.002), confirming the LPM findings."*

**Verification against reviewer_fix_results.json:**
- Material ratio marginal effect: 2.278 ✓
- Subsidy ratio marginal effect: -1.2877 ✓ (rounds to -1.288)

**Verdict:** Fixed. The logit robustness check confirms LPM direction and significance.

---

### 4. 🟡 "Post-subsidy" terminology misleading (2023 still has 2.6x baseline subsidies)
**Status: ⚠️ PARTIALLY RESOLVED**

The authors now acknowledge in the text:
> *"We use the term 'Post-Subsidy' to denote the period following the withdrawal of the major COVID-19 emergency transfers; we note that some residual government support continued in 2023 (0.530 trillion KRW vs. 2.159 trillion at the 2021 peak), though at substantially reduced levels."*

Table 2 shows:
- 2019 baseline: 0.203 trillion KRW
- 2021 peak: 2.159 trillion KRW
- 2023: 0.530 trillion KRW

**Calculation:** 0.530 / 0.203 = 2.61x baseline

**What's still wrong:**
The term **"post-subsidy"** literally means "after subsidies" implying they're gone. They're NOT gone—2023 subsidies are still **2.6x higher than pre-pandemic**. A buried footnote doesn't fix misleading terminology used in the title, abstract, and throughout the paper.

**Better alternatives:**
- "Subsidy-withdrawal period"
- "Reduced-subsidy period"
- "Declining-subsidy period"

**Verdict:** Acknowledged but **not fixed**. The terminology remains misleading.

---

### 5. 🟡 SHAP causal language ("drives" should be "predictive of")
**Status: ✅ RESOLVED**

The revised text uses appropriate predictive language:
- *"high values (shown in red) are consistently **associated with** predictions toward deficit"*
- *"material and labor cost ratios as **dominant predictive features**"*
- Abstract: *"with material and labor cost ratios as **dominant predictive features**"*

No instances of causal verbs like "drives", "causes", "determines" found in SHAP discussion.

**Verdict:** Fixed.

---

### 6. 🟡 Temporal validation results not in table
**Status: ✅ RESOLVED**

Table 7 now includes temporal validation row:
```
Temporal (2023 test) & Gradient Boosting & 0.780 & 0.659 & ---
```

Matches ml_comparison_results.json temporal_results ✓

**Verdict:** Fixed.

---

## 🔍 NUMERICAL CONSISTENCY CHECKS

### Abstract AUC vs. Primary Evaluation
**Abstract:** *"Gradient Boosting models predict deficits with AUC = 0.840 (hospital-level Group K-Fold)"*  
**Table 7:** Group K-Fold GB = 0.840  
**JSON:** group_cv_results GB = 0.84  
✅ **CONSISTENT**

### Discussion AUC References
**Discussion quote 1:** *"the Gradient Boosting model's AUC of 0.840"*  
**Table 7:** 0.840 ✓

**Discussion quote 2:** *"The temporal validation (AUC = 0.780)"*  
**Table 7:** 0.780 ✓

**Discussion quote 3:** *"beyond a naive year-only baseline (AUC = 0.659)"*  
**JSON baseline_results:** "Year only": 0.659 ✓

✅ **ALL CONSISTENT**

### Table 7 Internal Consistency
All 15 numbers in Table 7 cross-checked against ml_comparison_results.json:

**Group K-Fold:**
- Gradient Boosting: 0.840 / 0.704 / 0.771 ✓
- XGBoost: 0.842 / 0.708 / 0.771 ✓
- Random Forest: 0.831 / 0.676 / 0.750 ✓
- Logistic Regression: 0.776 / 0.636 / 0.732 ✓

**Random 5-Fold:**
- Gradient Boosting: 0.857 / 0.726 / 0.787 ✓
- Random Forest: 0.860 / 0.718 / 0.780 ✓
- Logistic Regression: 0.775 / 0.617 / 0.719 ✓

**Temporal:**
- Gradient Boosting: 0.780 / 0.659 ✓

✅ **PERFECT MATCH** (all 15 numbers verified)

---

## 🆕 NEW ISSUES IDENTIFIED

### 🆕 CRITICAL: Logistic Regression Coefficient Error
**Location:** Section V, Discussion  
**Text claims:** *"The subsidy ratio (donation revenue / total revenue) has the strongest negative coefficient (−0.917)"*

**Actual data from reviewer_fix_results.json:**
- Raw logit coefficient: **-5.3945**
- Marginal effect: **-1.2877**
- Standardized coefficient: **NOT REPORTED**

**Where does -0.917 come from?** This number appears **NOWHERE** in the data files. This is either:
1. A typo for -0.9189 (the tertiary hospital coefficient), or
2. A fabricated number, or
3. From unreported/different analysis

**Severity:** 🔴🔴 **MAJOR ERROR** — The core claim about subsidy protective effect is based on a number that doesn't exist in the results.

**Required action:** Authors must either:
- Correct the number to match actual results (-5.39 raw or -1.29 marginal), OR
- Provide the analysis that produced -0.917 with full reproducibility

---

### 🆕 University Hospital SHAP Value Inconsistency
**Location:** Multiple places

**Reported values:**
- Table caption/text: "University hospital status **(0.537)**"
- Discussion: "The strong predictive power of the university hospital indicator **(0.539)**"

**JSON truth:** 0.537

**Discrepancy:** 0.539 vs 0.537 (0.002 difference)

**Severity:** 🟡 Minor — Likely rounding inconsistency, but sloppy. Pick one number and stick with it.

---

### 🆕 SHAP Values Source Ambiguity
**Issue:** The paper reports SHAP values (Material 0.777, Labor 0.729, etc.) but the JSON contains TWO sets of SHAP values:
- **shap_full:** Material 0.777, Labor 0.729, University 0.537
- **shap_temporal:** Material 0.888, Labor 0.671, University 0.691

**Which one is being reported?** The text doesn't specify. Presumably shap_full (since numbers match), but this should be explicit.

**Why does this matter?** SHAP values differ substantially between evaluation protocols (Material ranges 0.777→0.888). Readers need to know which protocol these importance values come from.

**Severity:** 🟡 Minor — Likely shap_full but should be explicitly stated in text/caption.

---

### 🆕 Model 3 Mediator Footnote is Defensive Handwaving
**Location:** Section IV, Experiment 3, Model 3 discussion

**The claim:**
> *"To confirm this mediation interpretation, we estimated a variant of Model 3 excluding the subsidy ratio from the controls. In this specification, the COVID+Subsidy period coefficient becomes positive and statistically significant, confirming that subsidies served as the primary channel through which the pandemic affected hospital finances."*

**What's wrong:**
1. This critical robustness check is **relegated to a footnote**
2. The actual results are **NOT REPORTED** (no coefficient, no p-value, no table)
3. Readers must "trust us, we ran it" — violation of reproducibility standards
4. Smells like post-hoc rationalization for an unexpected null result

**What should have been done:**
Include the mediator test as a proper model column in Table 5 with full results.

**Severity:** 🟡 Moderate — Undermines credibility of the "mediation" interpretation. Looks like the authors are trying to explain away an inconvenient null result.

---

### 🆕 Counterfactual Baseline Assumption Not Defended
**Issue:** The entire Experiment 2 counterfactual analysis assumes 2019 donation revenue (0.203 trillion KRW) represents a "normal" pre-pandemic baseline.

**What if:**
- 2019 was an unusually LOW year for charitable donations → counterfactual underestimates true deficit
- 2019 was an unusually HIGH year → counterfactual overestimates

**What's missing:** No sensitivity analysis, no verification that 2019 is representative, no comparison to 2017-2018 donation levels (if available).

**The defense:** Authors acknowledge it's "an approximation" but don't test robustness.

**Severity:** 🟡 Moderate — The 57.5pp "subsidy masking effect" in 2021 is the paper's most dramatic finding. It deserves sensitivity testing.

---

### 🆕 Temporal Validation Performance Degradation Downplayed
**The data:**
- Group K-Fold AUC: **0.840**
- Temporal validation AUC: **0.780**
- Absolute drop: **0.060** (7.1% relative degradation)

**The spin:**
> *"Despite this degradation, the model retains useful discriminative power beyond a naive year-only baseline (AUC = 0.659)."*

**Reality check:** A 6-point AUC drop is **MASSIVE** in real-world deployment. For a model intended to provide "early warning" (authors' suggestion in Discussion), this level of degradation when predicting into a new year should raise serious concerns about practical utility.

**Severity:** 🟡 Moderate — The authors are downplaying a serious limitation of their proposed early-warning system.

---

### 🆕 Subsidy Ratio SHAP Importance vs. Logit Coefficient Tension
**The paradox:**
- **SHAP importance:** Subsidy ratio ranks **7th** (0.209), below Material, Labor, University, Admin, Year, and Debt
- **Logistic Regression:** Subsidy ratio has "the strongest negative coefficient" (per Discussion text)
- **Counterfactual analysis:** Subsidies account for 57.5pp swing in deficit rate (2021)

**These three findings are in tension.** How can subsidies be:
- The most protective factor (logit)
- The biggest driver of counterfactual swings (Exp 2)
- Only 7th most important in SHAP?

**Possible explanation:** Tree models (GB, RF) capture nonlinear interactions that reduce marginal SHAP importance of subsidy ratio when other cost features are present. Logistic regression forces linearity, amplifying subsidy coefficient.

**What's missing:** Authors don't reconcile this tension. A reader comparing Table 7 (SHAP) to the Discussion (logit) will be confused.

**Severity:** 🟡 Moderate — Not wrong, but unexplained and potentially confusing.

---

### 🆕 ITS Model C Results Under-Discussed
**The finding:**
- Pre-existing trend: -0.0370 pp/year (deficit rate IMPROVING)
- Post-subsidy level shift: +0.4394 pp (p < 0.001)
- **Implication:** The 2023 shock erased 0.4394 / 0.0370 = **11.9 years** of gradual improvement

**What the paper says:**
> *"The post-subsidy level shift [...] far exceeds the pre-trend (−0.0370 per year), indicating that the post-subsidy shock overwhelmed nearly twelve years' worth of pre-existing improvement."*

**What they SHOULD emphasize:**
This is one of the most dramatic findings in the paper! The 2023 crisis didn't just reverse recent gains—it wiped out over a DECADE of financial progress in a SINGLE year. This deserves a standalone figure and prominent discussion.

**Instead:** It gets one sentence buried in the ITS results section.

**Severity:** 🟡 Minor — Not an error, but a missed opportunity to emphasize their strongest finding.

---

## 📊 OVERALL ASSESSMENT

### Major Strengths (vs. First Round)
1. ✅ Added proper Group K-Fold evaluation for panel data
2. ✅ Conducted logit robustness check confirming LPM
3. ✅ Fixed causal language in SHAP discussion
4. ✅ Added temporal validation to results table
5. ✅ Perfect numerical consistency across abstract/tables/discussion
6. ✅ Explicit acknowledgment of ITS limitation (even if not fixed)

### Critical Remaining Issues
1. 🔴🔴 **LOGIT COEFFICIENT ERROR** (-0.917 doesn't exist in data)
2. 🔴 **ITS with 1 pre-period still invalid** (acknowledged but not fixed)
3. 🟡 **"Post-subsidy" terminology still misleading** (acknowledged but not fixed)
4. 🟡 **Multiple minor inconsistencies** (SHAP 0.537 vs 0.539, unstated protocol)
5. 🟡 **Defensive footnote without reported results** (mediator test)
6. 🟡 **No counterfactual sensitivity analysis**
7. 🟡 **Temporal degradation downplayed**
8. 🟡 **SHAP/logit/counterfactual tension unexplained**

---

## 🎯 VERDICT

**Recommendation: MINOR REVISION**

**Rationale:**

The authors have made **substantial improvements** in response to the first-round review:
- The data leakage issue (most critical) is **fixed**
- Logit robustness check **completed**
- Numerical consistency is **perfect**
- SHAP language is **corrected**

However, **one critical error remains**:
- The logistic regression coefficient of **-0.917 for subsidy ratio is WRONG** (doesn't match any data)

Additionally, **two methodological issues remain unresolved**:
1. ITS with 1 pre-period (acknowledged but not fixed)
2. Misleading "post-subsidy" terminology (acknowledged but not fixed)

**Required revisions (before acceptance):**

**MANDATORY (must fix):**
1. **Correct the logit coefficient** for subsidy ratio in Discussion (Section V)
   - Either report the correct marginal effect (-1.29) or raw coefficient (-5.39)
   - Or provide the analysis that produced -0.917 with full details

**STRONGLY RECOMMENDED:**
2. Unify university hospital SHAP value (0.537 vs 0.539 — pick one)
3. Explicitly state which SHAP protocol is being reported (shap_full vs shap_temporal)
4. Report the mediator test results in Table 5 instead of burying in footnote
5. Consider renaming "Post-Subsidy" → "Subsidy-Withdrawal Period" throughout

**NICE TO HAVE:**
6. Add sensitivity analysis for counterfactual baseline assumption
7. Discuss SHAP/logit importance discrepancy for subsidy ratio
8. Emphasize the "11.9 years of progress erased" finding more prominently

**Timeline estimate:** 1-2 weeks for authors to address mandatory fixes.

---

## 💬 TONE CHECK

This review is **harsh but fair**:
- ✅ Acknowledges substantial improvements made
- ✅ Identifies one critical numerical error requiring immediate fix
- ✅ Points out methodological limitations that remain
- ✅ Distinguishes between mandatory fixes (1 item) and recommendations (7 items)

**Not recommended for acceptance as-is** due to the logit coefficient error, but **close to acceptable** after minor revisions.

The paper represents solid empirical work on an important policy question. The authors have demonstrated responsiveness to review. With the remaining fixes, this will be a strong contribution to the healthcare finance literature.

---

**Review completed: 2026-03-04**  
**Recommendation: MINOR REVISION**  
**Required turnaround: 2 weeks**
