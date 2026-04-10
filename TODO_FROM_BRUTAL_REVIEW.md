# Revision TODO — Paper 2: Explainable ML Framework for Financial Distress

Extracted from `~/Documents/BRUTAL_REVIEW.md` (2026-04-05).
**Verdict:** MINOR TO MAJOR REVISION (stronger paper than #1 but still flawed).

---

## 🔴 Fatal flaws

### F1. "Framework" is just a standard ML pipeline
- **Under attack:** "four-stage explainable ML framework" (FE → multi-model → SHAP → validation)
- **Reviewer quote:** "Thousands of papers follow this exact workflow. Calling it a 'framework' is marketing, not science."
- **Action:** Either:
  - (a) Drop "framework" entirely. Rename as an application study of Korean hospital distress with explainability analysis.
  - (b) Actually make it a framework by contributing something generalizable: a new feature engineering recipe for cost-ratio data, a principled way to combine SHAP rankings with FE coefficients, a protocol for handling severe covariate shift like 2023.
- **Priority:** P0. This framing issue recurs throughout the paper.

### F2. Near-circular prediction (cost ratios → deficit)
- **Under attack:** Net income = Revenue − Costs. Cost ratios ARE costs/revenue. Features algebraically determine target. 0.952 AUC for operating deficit (Table 8) is the smoking gun.
- **Action:**
  - **Must address explicitly**. Add a section titled "Addressing the circularity concern" or similar.
  - Replicate analysis with **non-cost features only** (log_revenue, log_beds, is_university, is_public, is_tertiary, year) and report AUC. This quantifies how much predictive power comes from non-mechanical signal.
  - Alternative target: predict **future** deficit (t+1 or t+2 using features from t) — this breaks the algebraic identity.
  - Reframe: this is a descriptive/diagnostic model, not a causal predictor.
- **Priority:** P0. This is the most damaging critique — a reviewer can tank the paper on this alone.

### F3. Temporal validation covariate shift
- **Under attack:** Train 2019-2022 (34% deficit) → Test 2023 (69% deficit). AUC drops 0.842 → 0.780. You attribute to subsidy withdrawal post-hoc.
- **Action:**
  - Add a proper covariate-shift diagnosis: class prior shift, feature distribution shift (KS test), or density ratio estimation.
  - **Don't present 0.780 as evidence of robustness.** It's evidence of degradation.
  - Try calibration on 2023 (Platt scaling, isotonic) and report calibrated AUC separately.
  - Discuss what the model CAN vs CANNOT be used for when the deployment distribution shifts.
- **Priority:** P0

### F4. Naive counterfactual (SUTVA violation)
- **Under attack:** Assumes removing subsidies doesn't change hospital behavior (staff hiring, service expansion). Quote the paper's own footnote: "This analysis assumes no behavioral response to subsidy absence"
- **Action:**
  - Acknowledge SUTVA violation explicitly in methods AND limitations.
  - Add sensitivity analysis: what if 25%/50%/75% of subsidy would have been offset by behavioral response? Report the 57.5pp gap under each scenario.
  - Or: drop the counterfactual entirely and keep it as a descriptive policy observation.
- **Priority:** P0

### F5. Panel FE ≠ causal identification
- **Under attack:** SHAP = predictive importance; FE = observational association. Neither = causality. The 28.9pp post-subsidy coefficient has 6+ alternative explanations (inflation, labor market, regulatory, deferred COVID costs).
- **Action:**
  - Strip causal language everywhere. Replace "effect" with "association" or "change".
  - Add limitations paragraph explicitly listing alternative explanations for the 2023 jump.
  - OR: try to find a natural experiment / staggered subsidy withdrawal across hospitals to do a proper DiD (if feasible with your data).
- **Priority:** P0 for language fix; P2 if DiD is attempted.

---

## 🟠 Statistical sins

### S1. DeLong test non-significance ignored
- XGBoost vs GB vs RF all have p > 0.39 per DeLong. Paper emphasizes XGBoost as "best" anyway.
- **Action:** Report DeLong p-values in the model comparison table. State explicitly that differences are not statistically significant. Pick the model for SHAP analysis based on interpretability or parsimony, not AUC ordering.

### S2. SHAP vs coefficient reconciliation
- Reviewer thinks this section reads post-hoc.
- **Action:** Move the reconciliation explanation up-front (into methods or early results). Frame as a known phenomenon with citation (Apley & Zhu 2020 on ALE vs SHAP, or Lundberg 2020 on tree SHAP interpretations).

### S3. Sample size (825 obs, 5 folds = ~33 hospitals/fold)
- **Action:** Add learning curve analysis (AUC vs training size). Report bootstrap CIs for AUC. Discuss sample size limitation honestly.

### S4. No power analysis for subgroup tests
- 2019 vs 2023 tertiary comparison n=27 is underpowered
- **Action:** Post-hoc power analysis OR drop underpowered subgroup claims

### S5. Default hyperparameters defense is weak
- **Action:** Either properly tune with nested CV, or show the defaults work by reporting train/test gap per model.

---

## 🟡 Writing fixes

### W1. Strip overclaiming
- "extends financial distress prediction to this underexplored organizational class" → delete. Hospital distress prediction has decades of literature.
- "The framework generalizes to any organizational setting" → delete. Validated on ONE dataset.
- Remove "framework" marketing where possible (see F1).

### W2. Add missing baselines
- **Altman Z-score** — the obvious baseline, cite it and compare
- **Logistic regression** without cost ratios (addresses F2)
- **Simple threshold rules** (e.g., cost_ratio > 0.9)

### W3. Self-plagiarism risk with Paper 1
- Feature descriptions "nearly identical" across the two papers
- Limitations sections share phrasing
- **Action:** Rewrite the shared sections to differ. Or merge with Paper 1 (see strategic decision below).

---

## 🟢 Reproducibility

### R1. Ethical approval for hospital identification
- Paper names specific hospitals. Was IRB obtained?
- **Action:** Check with Ajou IRB or retroactively anonymize. This is a hard bar for IEEE Access.

### R2. Survivorship bias
- Balanced panel excludes hospitals that closed → biases toward healthy
- **Action:** Add unbalanced-panel robustness check. Explicitly discuss survivorship bias in limitations.

### R3. Feature selection 236 → 11
- Lacks systematic justification
- **Action:** Document the selection criteria (VIF, mutual information, domain expert, etc.) in methods or supplementary.

---

## 🔵 Impact upgrades

To move from MODERATE → strong practical impact:
- [ ] Forward prediction on 2024+ data (or commit to doing so after data release)
- [ ] Comparison with current Korean regulatory screening (MOHW, HIRA?)
- [ ] External validation on non-Korean hospital data (US/EU nonprofits?)
- [ ] Economic value analysis (cost of false positive intervention)

---

## 💣 Embarrassing questions — dry run

1. Cost ratios algebraically → deficit — isn't this circular? → **F2**
2. Why does SHAP rank labor ratio #2 but FE finds p=0.543? → **S2** + honest discussion
3. AUC 0.842 → 0.780 — at what point is robustness claim invalid? → **F3**
4. Have you tested framework generalizability on ANY other dataset? → **W1**
5. What if subsidized hospitals hired staff they wouldn't have otherwise? → **F4**
6. Why not compare with Altman Z-score? → **W2**
7. Survivorship bias from balanced panel? → **R2**
8. Your 2023 test has 69% deficit rate — is AUC=0.780 just predicting "most are in deficit"? → Add baseline "always predict majority class" benchmark
9. Why publish this separately from the anomaly detection paper? → **Strategic decision**
10. How is "framework" different from any competent ML project? → **F1**

---

## ⚠️ Strategic decision: combine with Paper 1?

Same recommendation as `project_hospital_anomaly/TODO_FROM_BRUTAL_REVIEW.md`:

**Merging is probably the right call.**

The combined paper would be:
> "Supervised vs Unsupervised Approaches to Hospital Financial Distress: A Comparative Study on Korean Hospital Data (2019-2023)"

This directly addresses:
- The reviewer's "why are these separate?" question
- Salami slicing concerns (both IEEE Access would likely reject on overlap)
- The "framework" overclaiming (comparison IS the contribution)
- Half of F2 circularity via side-by-side supervised/unsupervised comparison

**Venues better suited to the merged paper than IEEE Access:**
- Decision Support Systems
- Information Sciences
- Expert Systems with Applications
- Journal of Biomedical Informatics (if pitched medical-first)

---

## Rough sequencing

**Week 1:** F1 (framing rewrite) + W1 (language) + S1 (DeLong) + R3 (feature selection doc)
**Week 2:** F2 (non-cost-feature replication — this is the make-or-break experiment)
**Week 3:** F3 (covariate shift diagnosis) + F5 (strip causal language, add alternative explanations)
**Week 4:** F4 (SUTVA sensitivity) + R1 (IRB) + R2 (unbalanced panel)
**Week 5+:** W2 (Altman baseline) + forward prediction 2024 data if available

If merging with Paper 1: add weeks 6–7 for merged draft + rebuttal.
