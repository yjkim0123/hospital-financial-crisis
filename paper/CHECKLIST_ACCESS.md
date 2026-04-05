# Paper Checklist — IEEE Access Submission

**Paper:** "An Explainable Machine Learning Framework for Organizational Financial Distress Detection: Evidence from Korean Hospital Panel Data"
**File:** `main_access.tex`
**Date reviewed:** 2026-03-29

---

## 1. Title/Abstract Consistency with Content

| Item | Status | Notes |
|------|--------|-------|
| Title matches paper scope | ✅ PASS | "Explainable ML Framework" + "Organizational Financial Distress" + "Korean Hospital Panel Data" — all accurately represented |
| Abstract claims supported in body | ⚠️ **ISSUE** | See #3 below — abstract says GB "outperforms" XGBoost, but XGBoost has higher AUC |
| "Framework" claim justified | ✅ PASS | Four-stage framework clearly described in Sec. III |
| "Reusable" claim | ⚠️ WEAK | Only validated on one domain. Acknowledged in limitations but "reusable" is prominent in abstract |

---

## 2. All Tables/Figures Referenced in Text

### Tables Defined vs. Referenced

| Label | Defined (line) | Referenced in text? | Status |
|-------|----------------|---------------------|--------|
| `tab:panel_summary` | L254 | ✅ L249 | OK |
| `tab:financial_trajectory` | L301 | ✅ L293 | OK |
| `tab:cost_decomposition` | L325 | ✅ L294 | OK |
| `tab:features` | L356 | ✅ L351 | OK |
| `tab:ml_results` | L473 | ✅ L468 | OK |
| `tab:subsidy` | L570 | ✅ L565 | OK |
| `tab:subgroup` | L617 | ✅ L612 | OK |
| `tab:fe_results` | L666 | ✅ L661 | OK |
| `tab:its_results` | L721 | ❌ **NEVER REFERENCED** | 🔴 **BUG** — Table 9 (ITS results) is defined but never `\ref`'d in running text |

### Figures Defined vs. Referenced

| Label | Defined (line) | Referenced in text? | Status |
|-------|----------------|---------------------|--------|
| `fig:shap_bar` | L524 | ✅ L518 | OK |
| `fig:shap_summary` | L531 | ✅ L518, L541 | OK |
| `fig:counterfactual` | L597 | ✅ L565 | OK |
| `fig:subgroup` | L648 | ✅ L612 | OK |
| `fig:trajectory` | **NOT DEFINED** | Referenced at L168 | 🔴 **BUG** — `Fig.~\ref{fig:trajectory}` referenced in Sec. III but no such figure exists. Will produce "**??**" in compiled PDF |

### Figure Files in `/figures/` Not Used in Paper

| File | Included? | Notes |
|------|-----------|-------|
| `fig_financial_trajectory.png` | ❌ | Exists but not `\includegraphics`'d — possibly the intended `fig:trajectory`? |
| `fig_ml_comparison.png` | ❌ | Not used anywhere |
| `fig_shap_temporal.png` | ❌ | Not used anywhere |

---

## 3. Numbers in Abstract Match Numbers in Results

| Abstract Claim | Body Value | Match? | Notes |
|----------------|------------|--------|-------|
| 165 hospitals | Tab 1: 165 | ✅ | |
| 825 hospital-year observations | Tab 1: 825 | ✅ | |
| 2019–2023 | Throughout | ✅ | |
| 236 line items | Tab 1: 236 | ✅ | |
| 11 features | Tab 4: 11 rows | ✅ | |
| **GB AUC = 0.840** | Tab 5: GB AUC=0.840 | ✅ | |
| **"outperforming XGBoost (0.842)"** | Tab 5: XGB=0.842 | 🔴 **WRONG** | 0.840 < 0.842. GB does NOT outperform XGBoost. The body text (Sec V.A) correctly says "XGBoost achieves the highest AUC (0.842), closely followed by Gradient Boosting (0.840)." **Abstract contradicts results.** |
| RF (0.831) | Tab 5: 0.831 | ✅ | |
| LR (0.776) | Tab 5: 0.776 | ✅ | |
| Temporal AUC = 0.780 | Tab 5: 0.780 | ✅ | |
| Material SHAP = 0.777 | Sec V.B: 0.777 | ✅ | |
| Labor SHAP = 0.729 | Sec V.B: 0.729 | ✅ | |
| 57.5 pp gap | Tab 6: 57.5 pp (2021) | ✅ | |
| 28.9 pp, p<0.001 | Tab 7 Model 3a: +0.2894, p<0.001 | ✅ | |
| Distress 35.2% → 69.1% | Tab 2: 35.2% (2019), 69.1% (2023) | ✅ | |

### **Critical Fix Required:**
The abstract says "Gradient Boosting achieves AUC = 0.840 ... outperforming XGBoost (0.842)." Either:
- (a) Change to "XGBoost achieves AUC = 0.842 ... outperforming Gradient Boosting (0.840)" and use XGBoost as the primary model, or
- (b) Remove "outperforming" and say "with XGBoost achieving a comparable AUC = 0.842"

---

## 4. Statistical Claims Have p-values or CIs

| Claim | p-value/CI provided? | Status |
|-------|----------------------|--------|
| McNemar test (2019 vs 2023) | p = 4.91 × 10⁻¹¹ | ✅ |
| Wilcoxon signed-rank tests | "p < 0.001" | ✅ |
| Kruskal–Wallis H = 17.26 | p = 0.0002 | ✅ |
| χ² tests (subgroup) | p = 0.0004, p = 0.3265 | ✅ |
| Panel FE coefficients | All have p-values | ✅ |
| ITS coefficients | All have p-values | ✅ |
| Logistic regression marginal effect −1.288 | p = 0.002 | ✅ |
| AUC differences (0.840 vs 0.857) | ❌ No CI or test | ⚠️ Could add DeLong test or bootstrap CI for AUC differences |
| SHAP values | N/A (descriptive) | ✅ Appropriate — SHAP values are deterministic for a given model |

---

## 5. All References Cited in Text Exist in Bibliography

### Citations in text (33 unique keys):
All 33 cited keys exist in `refs.bib`. ✅ **PASS**

### Bib entries NOT cited in text (16 unused):
- `aha2020hospitals`
- `berwick2012eliminating`
- `chawla2002smote`
- `conover1999practical`
- `cutler2020covid`
- `dafny2005hospital`
- `gidwani2023changes`
- `jones2017predicting`
- `korea2024budget`
- `kruskal1952use`
- `lee2024impact`
- `mcnemar1947note`
- `oecd2021health`
- `oecd2023health`
- `who2020covid`
- `wilcoxon1945individual`

⚠️ **16 orphan references** — BibTeX won't include them, but they clutter the bib file. Consider cleaning.

---

## 6. Methodology Reproducibility

| Item | Status | Notes |
|------|--------|-------|
| Random seed | ✅ seed = 42 | Stated in Sec. IV.D |
| Python version | ✅ Python 3.10 | Sec. IV.C |
| scikit-learn version | ✅ v1.3 | Sec. IV.C |
| XGBoost version | ✅ v2.0 | Sec. IV.C |
| SHAP library version | ❌ **MISSING** | SHAP library version not specified |
| Hyperparameters | ✅ Defaults documented | "100 trees, max depth 3, learning rate 0.1" etc. |
| CV fold count | ✅ 5-fold | |
| Code availability | ✅ GitHub link | `https://github.com/yjkim0123/hospital-financial-crisis` |
| **Is the GitHub repo actually public?** | ❓ **UNVERIFIED** | Must confirm before submission |
| Winsorization bounds | ✅ 1st/99th percentiles | Sec. III.A |
| Missing value handling | ✅ Listwise deletion | Sec. III.A |
| Feature standardization | ✅ For LR only | Sec. III.B |
| statsmodels/linearmodels version (for FE) | ❌ **MISSING** | Panel FE package not specified |

---

## 7. Limitations Section Completeness

The limitations section (Sec. VI.D) lists **8 limitations**. Assessment:

| # | Limitation | Adequate? |
|---|-----------|-----------|
| 1 | Only tertiary/general hospitals | ✅ |
| 2 | Subsidy proxy imprecision | ✅ |
| 3 | Single pre-intervention year for ITS | ✅ |
| 4 | No definitive causal claims | ✅ |
| 5 | Survivorship bias from balanced panel | ✅ |
| 6 | Endogeneity of year/subsidy_ratio | ✅ |
| 7 | Default hyperparameters (no tuning) | ✅ |
| 8 | Single-domain validation | ✅ |

### Missing limitations:
- ❌ **No external validation dataset** — Model tested only on Korean hospitals; no out-of-sample domain test
- ❌ **Small sample size (n=825)** — Not explicitly flagged as a limitation relative to ML standards
- ❌ **No comparison to deep learning / recent SOTA** — Only compares 4 classical models; no neural baselines (TabNet, FT-Transformer, etc.)
- ❌ **Binary target simplification** — Net income < 0 is a crude proxy for "distress"; multi-year cumulative deficits or Altman-style continuous scores not considered
- ❌ **No feature selection robustness** — 11 features hand-picked; no ablation study, no LASSO/automatic selection comparison

---

## 8. Author Affiliations Correct

| Author | Expected | In paper | Status |
|--------|----------|----------|--------|
| Yongjun Kim | Dept. of Software, Ajou University | "Department of Software, Ajou University, Suwon 16499" | ✅ |
| Eun Jung Sun | Dept. of Accounting, Hannam University | "Department of Accounting, College of Economics and Business Administration, Hannam University, Daejeon 34430" | ✅ |
| Sun = Corresponding Author | Expected | ✅ Marked "(Corresponding Author)" | ✅ |
| Kim ORCID | | 0000-0003-4234-4883 | ✅ Present |
| Sun ORCID | | ❌ **MISSING** | ⚠️ IEEE Access encourages ORCID for all authors |

---

## 9. IEEE Access Format Compliance

| Requirement | Status | Notes |
|-------------|--------|-------|
| `\documentclass{ieeeaccess}` | ✅ | |
| `\maketitle` present | ✅ | |
| `\IEEEPARstart` used | ✅ | |
| Keywords block | ✅ | `\begin{IEEEkeywords}` |
| Section numbering (I, II, ...) | ✅ | Standard `\section` |
| Author bios with photos | ✅ | IEEEbiography blocks at end |
| References via BibTeX/IEEEtran | ✅ | `\bibliographystyle{IEEEtran}` |
| **Conflict of Interest declaration** | 🔴 **MISSING** | IEEE Access requires a COI statement |
| **Funding statement** | 🔴 **MISSING** | No funding/grant information (or explicit "no funding" statement) |
| Open Access license/copyright | ⚠️ | IEEE Access is open-access; copyright/license line added at production |
| Data Availability Statement | ✅ | Present |
| AI Declaration | ✅ | Present |
| Author Contributions (CRediT) | ✅ | Present |
| Double-column format | ✅ | ieeeaccess class handles this |
| `table*` for wide tables | ✅ | Used for Tab 7 (FE results) |
| `\balance` package loaded | ✅ | Column balancing available |

---

## 10. Hallucinated / Impossible Claims

| Claim | Assessment |
|-------|-----------|
| "outperforming XGBoost (0.842)" when GB=0.840 | 🔴 **FACTUAL ERROR** (not hallucinated but logically wrong) |
| "Fig.~\ref{fig:trajectory} (top-left)" in Sec. III | 🔴 References a figure that doesn't exist. The "(top-left)" phrasing suggests this was perhaps from a multi-panel figure that was removed or restructured |
| AUC=0.840 "well above naïve year-only baseline (AUC=0.659)" | ⚠️ The year-only baseline AUC is stated but never shown in any table. Should be documented |
| "near-census" of Korean hospitals | ✅ Plausible — 165 hospitals ≥300 beds is a large fraction of qualifying hospitals |
| 236 line items per observation | ✅ Plausible for Korean hospital financial disclosures |
| "framework generalizes to any organizational setting" | ⚠️ Strong claim, only tested on one domain |
| Revenue grew 23.1%, cost grew 29.7% | ✅ Consistent with Table 2 data (1410→1736 = 23.1%, 1384→1795 = 29.7%) |
| Cost increase 6.773조 KRW decomposition sums to 100% | ✅ 48.1+34.9+16.9 = 99.9% (rounding) |

---

## 11. Data Availability Statement

✅ **Present** — Section "Data Availability Statement" provides:
- KHIDI portal URL for raw data
- GitHub repo for analysis code

⚠️ **Verify that GitHub repo is public** and contains the promised code before submission.

---

## 12. Conflict of Interest Declaration

🔴 **MISSING** — No conflict of interest / competing interests statement found anywhere in the paper. IEEE Access requires this. Add:

```latex
\section*{Conflict of Interest}
The authors declare no conflict of interest.
```

---

## Summary of Critical Issues

### 🔴 Must Fix (5)
1. **Abstract error:** "outperforming XGBoost (0.842)" — GB (0.840) does NOT outperform XGBoost (0.842)
2. **Phantom figure reference:** `\ref{fig:trajectory}` in Sec. III references a figure that doesn't exist
3. **Orphan table:** `tab:its_results` (Table 9, ITS results) is never referenced in text
4. **Missing Conflict of Interest declaration** (IEEE Access mandatory)
5. **Missing Funding statement** (IEEE Access mandatory)

### ⚠️ Should Fix (6)
6. SHAP library version not specified
7. Panel econometrics library version not specified
8. Sun's ORCID missing
9. Year-only baseline AUC=0.659 not shown in any table
10. No CI or significance test for AUC comparisons between models
11. 16 unused entries in refs.bib (cosmetic but untidy)

### 💡 Consider (4)
12. Add ablation study for feature selection robustness
13. Add at least one neural baseline (TabNet, FT-Transformer)
14. Discuss binary deficit target as a limitation more explicitly
15. Verify GitHub repo is public and populated
