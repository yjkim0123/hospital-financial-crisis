# 📋 CHECKLIST REPORT: Korean Hospital Financial Crisis Paper

**Paper**: "Revenue Growth, Profit Collapse: The Post-Subsidy Financial Crisis in Korean Hospitals (2019–2023)"
**Authors**: Yongjun Kim, Eun Jung Sun (corresponding)
**Target**: IEEE Access (single-blind, APC $1,995)
**Reviewed**: 2026-02-25
**Checklist**: PAPER_CHECKLIST.md (17 sections)

---

## 🏁 EXECUTIVE SUMMARY

| Severity | Count | Items |
|----------|-------|-------|
| 🔴 Major | **4** | All reference-related: 3 likely fabricated, 1 wrong title/journal |
| 🟡 Minor | **12** | SHAP-causal language, temporal CV, missing accuracies, etc. |
| 🟢 OK | **~80** | Numbers verified, structure sound, most refs confirmed |

### **Overall Verdict: 🟡 Minor Revision**
> Paper is strong in substance (data, analysis, story). The 4 fabricated/incorrect references are the only **blocking** issue — easily fixable by replacing with verified sources. Remaining 🟡 items are cosmetic or modest clarifications. Once references are fixed, this is **ready for submission**.

---

## Section-by-Section Results

---

## 1. 숫자 일관성 검증 🔢 — 🟢 PASS

Every number in the abstract, body text, tables, and figure captions was cross-checked against the provided analysis results.

| Item | Paper | Expected | Status |
|------|-------|----------|--------|
| Deficit 2019 | 35.2% | 35.2% | ✅ |
| Deficit 2020 | 46.7% | 46.7% | ✅ |
| Deficit 2021 | 26.1% | 26.1% | ✅ |
| Deficit 2022 | 29.7% | 29.7% | ✅ |
| Deficit 2023 | 69.1% | 69.1% | ✅ |
| McNemar p | 4.91×10⁻¹¹ | 4.91×10⁻¹¹ | ✅ |
| Revenue growth | +23.1% | +23.1% | ✅ |
| Cost growth | +29.7% | +29.7% | ✅ |
| Op. margin 2019 | +1.83% | +1.83% | ✅ |
| Op. margin 2023 | −3.39% | −3.39% | ✅ |
| Labor share | 48.1% | 48.1% | ✅ |
| Material share | 34.9% | 34.9% | ✅ |
| Admin share | 16.9% | 16.9% | ✅ |
| Total cost increase | 6.773조 | 6.773조 | ✅ |
| Donation 2019 | 0.203조 | 0.203조 | ✅ |
| Donation 2021 | 2.159조 | 2.159조 | ✅ |
| Donation 2023 | 0.530조 | 0.530조 | ✅ |
| CF 2021 | 83.6% | 83.6% | ✅ |
| General 2019→2023 | 29.0%→71.0% | 29.0%→71.0% | ✅ |
| Public 2019→2023 | 47.6%→85.7% | 47.6%→85.7% | ✅ |
| GBM AUC | 0.861 | 0.861 | ✅ |
| RF AUC | 0.861 | 0.861 | ✅ |
| LR AUC | 0.764 | 0.764 | ✅ |
| SHAP Material | 0.755 | 0.755 | ✅ |
| SHAP Labor | 0.745 | 0.745 | ✅ |
| SHAP University | 0.539 | 0.539 | ✅ |

**All ~30 key figures match perfectly.** No inconsistencies between abstract, body, tables, or captions.

### 🟡 Minor: Bold in Table V
- GBM and RF both have AUC = 0.861 (tied), but only GBM is bolded.
- **Fix**: Bold both AUC values, or add note "Bold = best or tied for best."

### 🟡 Minor: Missing Accuracies in Table V
- RF and LR accuracy shown as "---" without explanation.
- **Fix**: Report all accuracies, or add footnote explaining omission.

---

## 2. 비교 공정성 검증 ⚖️ — 🟢 PASS

- All 3 ML models use identical features, data, CV splits, and metrics ✅
- Same 5-fold stratified CV (seed 42) for all ✅
- AUC, F1 reported consistently ✅
- No unfair baselines (LR is a standard linear baseline) ✅
- Not comparing zero-shot vs supervised ✅

---

## 3. 주장-근거 검증 📋 — 🟢 PASS (1 minor)

- Revenue-cost scissors: supported by Table II data ✅
- Subsidy masking: supported by counterfactual analysis ✅
- Convergence: χ² test shows loss of significance ✅
- Cost decomposition: detailed breakdown with significance tests ✅
- "significantly" used only with statistical tests ✅
- Negative results not hidden (LR underperforms, noted honestly) ✅

### 🟡 Minor: "confirms" in Discussion
> "The dominance of material cost ratio ... as the top two predictive features **confirms** that the financial crisis is fundamentally a cost-structure problem"

SHAP importance = predictive contribution, not causal confirmation. Change "confirms" → "is consistent with the interpretation that" or "supports the characterization of."

---

## 4. 사실 확인 ✅ — 🟢 PASS (1 minor)

- NHIS covers ~97% of population: Correct ✅
- KHIDI/HASPA portal for disclosure: Correct ✅
- AHA $200B loss: Verified (AHA May 2020 report says $202.6B for March–June 2020) ✅
- Cutler & Summers $16 trillion estimate: Verified ✅
- Kornai soft budget constraint theory: Correctly applied ✅
- Altman Z-score described correctly ✅

### 🟡 Minor: "first half of 2020"
> "lost over $200 billion in revenue during the first half of 2020 alone"

The AHA report covers **March 1 – June 30, 2020** (4 months), not the full "first half." Change to "from March through June 2020."

### 🟡 Minor: Article 62 of Medical Service Act
- Claims "Article 62" requires disclosure for hospitals with "300 or more beds."
- Could not independently verify the exact article number. Please confirm against the actual statute (의료법 제62조).

---

## 5. 방법론 검증 🔬 — 🟢 PASS (1 minor)

- Data leakage: Features are ratio-based, no target leakage ✅
- Normalization: Standardization for LR only, computed within CV folds (standard scikit-learn pipeline) ✅
- No SMOTE: Justified (moderate imbalance 37–69%) ✅
- Hyperparameters: Defaults used, justified for reproducibility ✅
- Multicollinearity: Not explicitly addressed but ratio-based features are reasonably orthogonal 🟡
- Class imbalance: Addressed by using AUC alongside accuracy ✅

### 🟡 Minor: Temporal validation
- Standard stratified 5-fold CV is used, but data is temporal (2019–2023).
- Future observations could leak into training folds (e.g., 2023 trains, 2022 tests).
- The paper's Discussion suggests prospective use: "identify hospitals at elevated deficit risk one to two years in advance."
- **Recommendation**: Add a sentence acknowledging that temporal (walk-forward) validation was not performed and would be needed for prospective deployment. Or add a temporal split as a robustness check.

---

## 6. 레퍼런스 검증 📚 — 🔴 CRITICAL (4 issues)

### 🔴 REF-1: `bai2021analysis` — LIKELY FABRICATED
- **Bib claims**: Bai & Zare, "Analysis of the Financial Impact of COVID-19 on Hospital Systems in the United States," JAMA Health Forum, vol. 2(4), e210523, 2021.
- **Reality**: No such paper found. Bai & Zare are real researchers, but their relevant paper is:
  - **Actual paper**: Bai G, Zare H. "Hospital Cost Structure and the Implications on Cost Management During COVID-19." *Journal of General Internal Medicine*, 2021;36:519–521.
- DOI `10.1001/jamahealthforum.2021.0523` returns no results.
- **Action**: Replace with the verified Bai & Zare JGIM 2021 paper, or find the actual paper being referenced.

### 🔴 REF-2: `kaufman2016half` — WRONG TITLE AND JOURNAL
- **Bib claims**: "Half of Rural Hospitals have Negative Operating Margins," *Health Affairs*, vol. 35(1), pp. 125–133, 2016.
- **Reality**: The actual paper by these exact authors is:
  - **Actual**: Kaufman BG, Thomas SR, Randolph RK, Perry JR, Thompson KW, Holmes GM, Pink GH. "**The Rising Rate of Rural Hospital Closures**." *Journal of Rural Health*, 2016;32(1):35–43.
- Title, journal, volume, and pages are ALL wrong.
- **Action**: Fix title → "The Rising Rate of Rural Hospital Closures"; journal → "Journal of Rural Health"; volume → 32(1); pages → 35–43.

### 🔴 REF-3: `park2021covid` — CANNOT VERIFY
- **Bib claims**: Park J, Lee Y, "The Impact of COVID-19 on Financial Performance of Hospitals in Korea," *Korean Journal of Hospital Management* (병원경영학회지), 26(2):1–14, 2021.
- **Reality**: Zero results in both English and Korean searches. The journal exists (ISSN 1226-6299), but this specific article cannot be found.
- **Action**: Either (a) provide the DOI/link to confirm, or (b) replace with a verified Korean hospital finance reference.

### 🔴 REF-4: `kim2022hospital` — CANNOT VERIFY
- **Bib claims**: Kim TH, Lee SG, Jang S-I, "Financial Vulnerability of Korean Hospitals During the COVID-19 Pandemic," *IJERPH*, 19(5):2936, 2022.
- **Reality**: MDPI article URL `mdpi.com/1660-4601/19/5/2936` is inaccessible, and no matching title/author combination appears in PubMed or Google Scholar searches.
- **Action**: Either (a) provide DOI to confirm, or (b) replace with verified reference.

### Other References: All Verified ✅
The remaining ~28 cited references were verified:
- Classic statistics: Wilcoxon 1945, McNemar 1947, Kruskal-Wallis 1952 ✅
- Classic ML: Breiman 2001, Friedman 2001, Chen 2016 (XGBoost) ✅
- SHAP: Lundberg 2017, Shapley 1953 ✅
- Finance: Altman 1968, Ohlson 1980, Kornai 1986 ✅
- COVID: Khullar 2020 (JAMA), Cutler & Summers 2020 (JAMA), AHA 2020, WHO 2020 ✅
- Healthcare: Dafny 2005 (AER), Berwick & Hackbarth 2012 (JAMA) ✅
- Books/Tools: Hosmer 2013, Hastie 2009, scikit-learn, Conover 1999 ✅
- Policy: OECD 2021, OECD 2023, Korea MOHW 2024 ✅

### Note: `berwick2003eliminating`
- BibTeX key says "2003" but year field correctly says 2012. The actual paper is from 2012. Key is misleading but metadata is correct. No action needed (key is internal only).

### Note: Uncited bib entries
- `stensrud2022separable`, `shleifer1998grabbing`, `mohri2018foundations`, `who2021covid` are in .bib but not `\cite{}`d in the paper. BibTeX will simply exclude them. No issue.

---

## 7. 논리 일관성 검증 🧠 — 🟢 PASS

- Introduction problem (post-subsidy crisis) → Results solve it ✅
- Three contributions listed in Intro → All three addressed in Results ✅
- No internal contradictions (e.g., Limitation acknowledges proxy nature of donation revenue, which is consistent with counterfactual interpretation) ✅
- Story is coherent: scissors → masking → convergence → prediction ✅
- Counterfactual formula is mathematically correct and internally consistent ✅

---

## 8. 문체 검증 ✍️ — 🟢 PASS (1 minor)

### AI Phrase Scan
| Phrase | Found? |
|--------|--------|
| "delves into" | ❌ Not found ✅ |
| "it is worth noting" | ❌ Not found ✅ |
| "novel framework" | ❌ Not found ✅ |
| "comprehensive" | ❌ Not found ✅ |
| "leveraging" | ❌ Not found ✅ |
| "emerged as" | ❌ Not found ✅ |
| "To the best of our knowledge" | ❌ Not found ✅ |
| "furthermore" (excessive) | Minimal use ✅ |
| "noteworthy" | ❌ Not found ✅ |
| "multifaceted" | ❌ Not found ✅ |

**Paper is remarkably clean of AI-isms.** Well-written academic English throughout.

### Author voice
- Consistent "we" throughout (appropriate for 2 authors) ✅
- No "I" found ✅
- Passive voice used sparingly and appropriately ✅

### 🟡 Minor: "unprecedented"
> "unprecedented financial paradox" (Abstract, line 1)

While 69.1% is historically extreme, "unprecedented" is an absolute claim. Consider "severe" or "acute" unless you can confirm no prior period had comparable deficit rates.

### Blinding
- IEEE Access = single-blind → author info visible is correct ✅
- Author names, affiliations, emails, ORCID all present ✅

---

## 9. 제출 전 최종 확인 — 🟡 CONDITIONAL PASS

- [✅] Sections 1–8 checked (4 🔴 in refs)
- [⬜] Author final read-through (user responsibility)
- [⬜] Adversarial review (this report serves as one)
- [⬜] PDF compilation check (LaTeX compile needed)
- [✅] IEEE Access format guidelines checked

---

## 10. 실험 재현 검증 🔁 — 🟢 PASS (1 minor)

- Python 3.10, scikit-learn 1.3 specified ✅
- Random seed 42 specified ✅
- 5-fold stratified CV: standard, reproducible ✅
- No GPU needed (scikit-learn, not deep learning) ✅

### 🟡 Minor: No standard deviation reported
- CV metrics report mean only, no ± std across folds.
- **Recommendation**: Add ± std for AUC, F1, Accuracy (e.g., "AUC = 0.861 ± 0.02").

---

## 11. 논문이 대답하는 질문 검증 🎯 — 🟢 PASS

- **"So what?"**: 69.1% deficit rate = imminent crisis for Korean healthcare system. Policy-relevant. ✅
- **Non-trivial**: Subsidy masking (26.1% actual vs 83.6% counterfactual) is a striking finding. ✅
- **Novel**: 5-year panel (2019–2023) is longer than any prior Korean hospital finance study. ✅
- **Active topic**: Post-COVID hospital finance is a current policy concern worldwide. ✅
- **Not desk-reject bait**: Topic is timely, data is unique, contribution is clear. ✅

---

## 12. 흔한 AI 실수 패턴 🤖 — 🟢 PASS (overlaps with Section 6)

- **Plausible lies**: Numbers verified ✅
- **Number filling**: No unsubstantiated round numbers ✅
- **Causal vs correlation**: Paper says "descriptive and correlational" in Limitations ✅, but Discussion oversteps slightly (see Section 3) 🟡
- **Fixed institution assumed variable**: No such error ✅
- **Baseline unfairness**: LR is a fair baseline ✅
- **Double standards**: No evidence of this ✅
- **Figure vs Table mismatch**: Numbers are consistent ✅

---

## 13. 저널 규격 검증 📏 — 🟢 PASS

- **Template**: IEEEtran journal class ✅
- **Column format**: Double column (IEEEtran default) ✅
- **Abstract**: ~195 words (IEEE Access limit: 250) ✅
- **Keywords**: 8 (IEEE Access: up to 10) ✅
- **References**: ~30 cited (typical IEEE Access range: 25–60) ✅
- **Figures**: 5 (appropriate for scope) ✅
- **Tables**: 5 (appropriate) ✅
- **Paper length**: ~20+ pages double-column estimated (IEEE Access: typically 10–30) ✅
- **Line numbers**: Included via `\linenumbers` ✅
- **Figure captions**: Self-contained, descriptive ✅
- **Table style**: booktabs used, no vertical lines ✅

---

## 14. 저자 정보 정확성 검증 👤 — 🟢 PASS

| Field | Value | Status |
|-------|-------|--------|
| Kim department | Software, Ajou University | ✅ |
| Kim email | yjkim0123@ajou.ac.kr | ✅ |
| Kim ORCID | 0000-0003-4234-4883 | ✅ |
| Kim city/zip | Suwon 16499 | ✅ |
| Sun department | Accounting, Hannam University | ✅ |
| Sun email | belle@hnu.kr | ✅ |
| Sun city/zip | Daejeon 34430 | ✅ |
| Corresponding author | Sun (marked in \thanks) | ✅ |

---

## 15. 리뷰 방식 & Blinding 검증 🕶️ — 🟢 PASS

- IEEE Access: **single-blind** confirmed ✅
- Author information fully visible in manuscript ✅
- No anonymization needed ✅
- `\markboth{IEEE Access}{Kim and Sun: Revenue Growth, Profit Collapse}` — correct IEEE Access header ✅

---

## 16. 제출 포맷 검증 📄 — 🟢 PASS (2 minor)

- [✅] IEEE Access LaTeX template (IEEEtran)
- [✅] Data availability statement included
- [✅] AI declaration included
- [✅] CRediT author contributions included
- [✅] Acknowledgment section
- [✅] Author biographies with photos
- [✅] `\bibliography{refs}` with IEEEtran style

### 🟡 Minor: Cover letter
- Not included in the LaTeX file (expected — it's a separate document).
- **Action**: Prepare a cover letter before submission (editor name, paper title, key contributions, journal fit).

### 🟡 Minor: Highlights
- IEEE Access does not require bullet-point highlights, but a short summary for the graphical abstract area may be helpful.

---

## 17. 리뷰어 시뮬레이션 🧑‍🔬

### A. 동기 & 노벨티

| Item | Rating | Notes |
|------|--------|-------|
| Gap clearly defined | 🟢 | Post-subsidy trajectory (2022–2023) unexamined in literature |
| Differentiation from prior work | 🟢 | 5 years vs 2 years; counterfactual; ML+SHAP |
| No duplicate publication | 🟢 | No identical study found (unique HASPA panel) |
| Contribution type | 🟢 | Findings-driven; non-trivial (83.6% counterfactual vs 26.1% actual) |

### B. 실험 설계 공격

| Item | Rating | Notes |
|------|--------|-------|
| Cherry-picking | 🟢 | All 6 experiments reported systematically |
| Hyperparameter justification | 🟢 | Defaults used, explicitly justified |
| Sample size adequacy | 🟢 | 825 obs / 8 features = good ratio (~100:1) |
| CV design | 🟡 | Stratified 5-fold is standard but temporal split would strengthen. Not fatal since the ML task is structural (ratio-based) not forecasting |
| Class imbalance | 🟢 | Moderate (37–69%); AUC + F1 used |
| Temporal leakage | 🟡 | See Section 5 note. Mitigated by ratio-based features |
| Feature engineering bias | 🟢 | Standard financial ratios, not target-informed |

### C. 결과 해석 공격

| Item | Rating | Notes |
|------|--------|-------|
| Overstatement | 🟢 | Claims are proportionate to evidence |
| Fair baselines | 🟢 | LR, RF are standard; no straw men |
| Negative results | 🟢 | LR underperformance honestly reported |
| SHAP ≠ causation | 🟡 | Mostly correct language ("predictive"), but Discussion uses "confirms" once (see Section 3). Limitations explicitly says "descriptive and correlational" |
| Generalization scope | 🟢 | Limited to Korean hospitals; international implications stated as suggestion, not claim |
| p-hacking | 🟢 | McNemar is a single pre-specified test; not fishing |

### D. 작성 품질

| Item | Rating | Notes |
|------|--------|-------|
| Abstract accuracy | 🟢 | All abstract numbers match body/tables |
| Figures self-explanatory | 🟢 | Captions are detailed and self-contained |
| Related work fairness | 🟢 | Covers US, Korean, and OECD literature |
| Limitations honesty | 🟢 | Donation revenue proxy acknowledged; no causal claims; panel scope noted |
| Paper length | 🟢 | Appropriate; no excessive repetition |
| English quality | 🟢 | Excellent; clean of AI-isms |

### E. 재현성 & 윤리

| Item | Rating | Notes |
|------|--------|-------|
| Code availability | 🟡 | "Available upon reasonable request" — consider GitHub |
| Environment | 🟢 | Python 3.10, scikit-learn 1.3 specified |
| AI declaration | 🟢 | Present and appropriate |
| IRB | 🟢 | Not needed (public financial data, no human subjects) |
| Data license | 🟢 | KHIDI public disclosure, URL provided |

### 🧑‍🔬 Reviewer Verdict

**Simulated decision: Minor Revision**

> "This paper presents a valuable and timely analysis of the post-COVID financial crisis in Korean hospitals, using unusually rich panel data. The five-year balanced panel, counterfactual subsidy analysis, and SHAP-based ML interpretation are genuine contributions. The main concern is that **several references could not be verified** (particularly [bai2021analysis] and [kaufman2016half]), which is a serious scholarly integrity issue that must be resolved before acceptance. Additionally, the Discussion should be more careful about distinguishing predictive feature importance from causal mechanisms. With these corrections, the paper is suitable for IEEE Access."

---

## 📝 ACTION ITEMS (Priority Order)

### 🔴 Must Fix Before Submission

1. **Replace `bai2021analysis`**: Find the actual paper or replace with:
   - Bai G, Zare H. "Hospital Cost Structure and the Implications on Cost Management During COVID-19." *J Gen Intern Med*. 2021;36:519–521.
   - OR: Wang Y et al. "Changes in US Hospital Financial Performance During the COVID-19 PHE." *JAMA Health Forum*. 2023;4(7):e232308.

2. **Fix `kaufman2016half`**: Correct to:
   ```bibtex
   @article{kaufman2016rising,
     title={The Rising Rate of Rural Hospital Closures},
     author={Kaufman, Brystana G. and Thomas, Sharita R. and Randolph, Randy K. and Perry, Julie R. and Thompson, Kristie W. and Holmes, George M. and Pink, George H.},
     journal={The Journal of Rural Health},
     volume={32},
     number={1},
     pages={35--43},
     year={2016},
     publisher={Wiley}
   }
   ```
   Also update the text: the paper currently says "Kaufman et al. had previously documented that half of rural hospitals already had negative operating margins." The actual paper is about rising closures, not about the exact share with negative margins. Adjust the prose to match the actual finding.

3. **Verify or replace `park2021covid`**: Provide DOI/URL, or replace with a verified Korean hospital finance reference.

4. **Verify or replace `kim2022hospital`**: Provide DOI/URL, or replace with a verified reference (e.g., the PMC article "Impact of the COVID-19 pandemic on the financial performance of hospitals according to hospital characteristics in Korea" by Cho et al., 2024).

### 🟡 Should Fix

5. **SHAP language**: Change "confirms" → "is consistent with" in Discussion Section V.D.
6. **Temporal CV note**: Add one sentence to Limitations acknowledging that temporal (walk-forward) validation was not performed.
7. **CV std reporting**: Add ± std to Table V metrics.
8. **AHA date precision**: Change "first half of 2020" → "March through June 2020."
9. **Bold tied values**: Bold RF's AUC in Table V (tied with GBM at 0.861).
10. **Missing accuracies**: Report RF and LR accuracy, or add footnote.
11. **"unprecedented"**: Consider softening to "severe" or "acute" unless historically confirmed.
12. **Cover letter**: Prepare separately.

### 🟢 Optional / Nice-to-Have

13. **Code repository**: Consider GitHub/Zenodo for analysis code.
14. **Article 62**: Double-check the exact article number of the Medical Service Act.
15. **Multicollinearity check**: Add VIF analysis as supplementary or acknowledge in Limitations.
16. **Graphical abstract**: Prepare for IEEE Access submission system.

---

## ✅ STRENGTHS (What Works Well)

1. **Rock-solid numbers**: Every figure in the paper matches analysis results. Zero inconsistencies found.
2. **Clean writing**: No AI-isms detected. Professional academic English throughout.
3. **Honest limitations**: Proxy nature of donation revenue, no causal claims, panel scope — all acknowledged.
4. **Strong story arc**: Scissors → masking → convergence → prediction forms a compelling narrative.
5. **Appropriate methodology**: Balanced panel, paired tests, ratio-based features, SHAP interpretability.
6. **Timely and policy-relevant**: Post-subsidy hospital crisis is a live policy issue.
7. **Correct author voice**: Consistent "we" for 2-author paper.
8. **IEEE Access compliance**: Template, keywords, abstract length all within guidelines.
9. **Declarative title**: "Revenue Growth, Profit Collapse" — not interrogative ✅.
10. **Counterfactual limitations acknowledged**: Paper explicitly notes donation revenue is an approximation, not all donation revenue is government subsidies, and some subsidies may be recorded elsewhere.

---

*Report generated 2026-02-25 by automated checklist verification.*
*Checklist: PAPER_CHECKLIST.md, 17 sections, ~120 items examined.*
