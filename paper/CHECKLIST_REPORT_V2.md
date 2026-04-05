# CHECKLIST REPORT V2 — Korean Hospital Financial Crisis Paper

**Paper**: Revenue Growth, Profit Collapse: The Post-Subsidy Financial Crisis in Korean Hospitals (2019–2023)  
**Authors**: Yongjun Kim & Eun Jung Sun  
**Target Journal**: IEEE Access (single-blind, APC $1,995)  
**Reviewed**: 2026-02-25  
**Version**: v2 (Panel FE + ITS added, 4 refs replaced, Discussion revised)

---

## EXECUTIVE SUMMARY

| Severity | Count |
|----------|-------|
| 🔴 Major | **1** |
| 🟡 Minor | **11** |
| 🟢 OK | **5 sections fully clean** |

**Overall Verdict**: ✅ **Minor Revision** (after fixing the 1 Major reference issue)

The v2 revision successfully resolved all 4 Major reference issues from v1. However, one replacement reference (`park2024impact`) still has **incorrect authors and article number**. This must be fixed before submission. The 11 Minor issues are mostly cosmetic/editorial and can be resolved in a single pass.

---

## 🔴 MAJOR ISSUES

### M1. Reference `park2024impact` — Wrong Authors & Article Number

**Location**: `refs.bib` line for `park2024impact`, and in-text citations in Section II (Related Work)

**Problem**: The bib entry lists:
- Authors: `Park, Munjae and Cho, Kyoung Hee`
- Pages: `e39340`

**Actual paper** (verified via PubMed/PMC/LWW):
- Author: **Lee, J-H** (single author)
- Pages: **e39467**
- Citation: Lee J-H. *Medicine* 2024;103:34(e39467)
- PMC: PMC11346876

The title, journal, year, volume, and issue are correct — but the **authors are fabricated** and the article number is wrong. "Park Munjae" and "Cho Kyoung Hee" do not appear to be real authors of this paper.

**In-text impact**: The paper says "Park and Cho~\cite{park2024impact} analyzed the financial impact of COVID-19 on 255 Korean general hospitals from 2016 to 2021" — the facts about the paper (255 hospitals, 2016–2021) match the actual Lee J-H paper, but the author attribution is wrong.

**Fix required**:
1. Update `refs.bib`: change key to `lee2024impact`, author to `Lee, Jeong-Hoon` (or `Lee, J-H`), pages to `e39467`
2. Update all `\cite{park2024impact}` → `\cite{lee2024impact}` in `main.tex`
3. Update in-text references from "Park and Cho" to "Lee"
4. Verify the actual author name from the PubMed entry

---

## 🟡 MINOR ISSUES

### m1. Arithmetic Error in ITS Discussion (Section IV.D)

**Location**: Experiment 4, ITS Model B discussion

**Text**: "The 4.5 percentage point reduction from Model A ($0.3394 - 0.2894 = 0.050$)"

**Problem**: The formula correctly gives 0.050 (= 5.0 pp), but the narrative says "4.5 percentage point". Should be **"5.0 percentage point"**.

**Fix**: Change "4.5" → "5.0"

---

### m2. Minimum Wage Claim — Overstated by 2×

**Location**: Section IV.A.3 (Cost Decomposition), paragraph on labor cost drivers

**Text**: "the Korean government increased the minimum wage by approximately 30% between 2019 and 2023"

**Actual data** (Korean Minimum Wage Commission):
- 2019: 8,350원/hour
- 2023: 9,620원/hour
- Change: (9,620 − 8,350) / 8,350 = **15.2%**, not ~30%

Note: From 2018 (7,530원) to 2023, the increase is ~28%. The 30% figure might have been confused with the broader 2017–2023 window (48.7%).

**Fix**: Change "approximately 30%" → "approximately 15%" (or adjust timeframe to "since 2017" if the broader period is intended)

---

### m3. Abstract Exceeds IEEE Access Word Limit

**Estimated word count**: ~287 words  
**IEEE Access limit**: 250 words (per template guidelines)

**Fix**: Trim 35–40 words. Candidates for cutting:
- The sentence about keywords in KHIDI data granularity
- The detailed ITS numbers (keep one headline result)

---

### m4. Cost Decomposition Shares Sum to 99.9%

**Location**: Table III and text

**Numbers**: 48.1% + 34.9% + 16.9% = 99.9%, but Total row shows 100.0%

**Fix**: Either adjust one share (e.g., 48.1% → 48.2%) or add a footnote "Due to rounding, components may not sum to exactly 100%"

---

### m5. ITS Models Labeled A, B, D — Missing C

**Location**: Table VII and Section IV.D

**Problem**: Models jump from B to D. Reviewers may ask what happened to Model C.

**Fix**: Either rename D → C, or add a footnote: "Model C (net income margin specification) omitted for space; results consistent with deficit models."

---

### m6. ML Table Missing Accuracy Values

**Location**: Table VI — Random Forest and Logistic Regression Accuracy columns show "---"

**Problem**: Checklist rule: no "---" without explanation. If accuracy was computed, report it; if not, explain why.

**Fix**: Report the values, or add a footnote: "RF and LR accuracy omitted; AUC and F1 are preferred metrics for imbalanced classification."

---

### m7. ML Table Bold Inconsistency

**Location**: Table VI

**Problem**: GBM and RF both have AUC = 0.861, but only GBM is bolded. Table note says "Best values in bold."

**Fix**: Bold RF's AUC = 0.861 as well, since it ties for best.

---

### m8. Causal Language vs. Limitations Tension

**Location**: Section III.E says FE "strengthening causal interpretation"; Discussion says "strengthens the causal interpretation". But Limitations Section VI.A says "our analysis is descriptive and correlational; we do not establish causal relationships."

**Problem**: Inconsistent framing. The paper uses quasi-causal panel methods (FE, ITS) but then says "correlational."

**Fix**: Revise Limitations to: "While panel fixed effects and ITS designs strengthen causal interpretation relative to cross-sectional analysis, we do not establish definitive causal relationships" — this acknowledges the spectrum rather than the binary.

---

### m9. Temporal Leakage in ML Cross-Validation

**Location**: Section III.F.3

**Problem**: Year is included as a feature, but 5-fold CV uses random splits (not temporal). This means 2023 data can train models predicting 2019, which inflates performance. Since the paper's goal is interpretability (SHAP) not forecasting, the impact is limited, but a reviewer may flag it.

**Fix**: Add a sentence: "We note that our cross-validation uses random rather than temporal splits, as the goal is to identify predictive features rather than to develop a forecasting model. Temporal validation would be appropriate if the model were deployed for prospective monitoring."

---

### m10. `berwick2003eliminating` Bib Key Year Mismatch

**Location**: `refs.bib`

**Problem**: Bib key says `berwick2003eliminating` but the actual year in the entry is `2012` (which is correct — the paper is from JAMA 2012). This doesn't affect output but is a cosmetic inconsistency.

**Fix**: Rename key to `berwick2012eliminating` and update the `\cite{}` call.

---

### m11. Code Availability

**Location**: Data Availability Statement

**Text**: "Analysis code is available from the corresponding author upon reasonable request."

**Problem**: IEEE Access encourages open data/code. "Upon request" is the weakest form of code sharing.

**Fix**: Consider uploading code to GitHub or Zenodo with a DOI, or at minimum note plans for code availability post-acceptance.

---

## SECTION-BY-SECTION CHECKLIST

### Section 1: Number Consistency 🔢 — 🟢 OK (with m1, m4 noted above)

All key numbers cross-verified against reference data:

| Metric | Reference | Paper | Match? |
|--------|-----------|-------|--------|
| Deficit rate trajectory | 35.2→46.7→26.1→29.7→69.1 | ✅ | ✅ |
| McNemar p-value | 4.91e-11 | ✅ | ✅ |
| Revenue growth | +23.1% | ✅ | ✅ |
| Cost growth | +29.7% | ✅ | ✅ |
| Operating margin | +1.83% → −3.39% | ✅ | ✅ |
| Cost decomp: Labor | 48.1%, 3.259조 | ✅ | ✅ |
| Cost decomp: Material | 34.9%, 2.365조 | ✅ | ✅ |
| Cost decomp: Admin | 16.9%, 1.147조 | ✅ | ✅ |
| Cost decomp: Total | 6.773조 | ✅ | ✅ |
| Donation rev 2019 | 0.203조 | ✅ | ✅ |
| Donation rev 2021 | 2.159조 | ✅ | ✅ |
| Donation rev 2023 | 0.530조 | ✅ | ✅ |
| Counterfactual 2021 | 83.6% | ✅ | ✅ |
| General hosp deficit | 29.0% → 71.0% | ✅ | ✅ |
| Public hosp deficit | 47.6% → 85.7% | ✅ | ✅ |
| GBM AUC | 0.861 | ✅ | ✅ |
| RF AUC | 0.861 | ✅ | ✅ |
| LR AUC | 0.764 | ✅ | ✅ |
| SHAP: Material | 0.755 | ✅ | ✅ |
| SHAP: Labor | 0.745 | ✅ | ✅ |
| SHAP: University | 0.539 | ✅ | ✅ |
| FE Model 1: year_2023 | +0.3288, p<0.001 | ✅ | ✅ |
| FE Model 1: material | +1.6796, p=0.010 | ✅ | ✅ |
| FE Model 1: subsidy | −0.1913, p=0.025 | ✅ | ✅ |
| FE Model 2: subsidy | +0.7573, p<0.001 | ✅ | ✅ |
| FE Model 2: material | −2.7224, p<0.001 | ✅ | ✅ |
| FE Model 2: R² | 0.4722 | ✅ | ✅ |
| FE Model 3: covid | +0.0174, p=0.663 | ✅ | ✅ |
| FE Model 3: post_sub | +0.1361, p=0.003 | ✅ | ✅ |
| FE Model 4: post_sub | +0.1013, p=0.024 | ✅ | ✅ |
| FE Model 4: pub×post | +0.1156, p=0.085 | ✅ | ✅ |
| FE Model 4: uni×post | −0.1183, p=0.072 | ✅ | ✅ |
| ITS A: covid_sub | −0.0101, p=0.778 | ✅ | ✅ |
| ITS A: post_sub | +0.3394, p<0.001 | ✅ | ✅ |
| ITS B: covid_sub | −0.0166, p=0.647 | ✅ | ✅ |
| ITS B: post_sub | +0.2894, p<0.001 | ✅ | ✅ |
| ITS D: time | −0.0370, p=0.007 | ✅ | ✅ |
| ITS D: post_level | +0.4394, p<0.001 | ✅ | ✅ |

Abstract ↔ Body ↔ Tables ↔ Conclusion: **All consistent**.

Derived numbers verified:
- Revenue growth: (1736−1410)/1410 = 23.12% → 23.1% ✅
- Cost growth: (1795−1384)/1384 = 29.68% → 29.7% ✅
- "overwhelmed nearly twelve years": 0.4394/0.0370 = 11.88 ≈ 12 ✅

---

### Section 2: Comparison Fairness ⚖️ — 🟢 OK

- ML models compared using same data, same CV, same metrics ✅
- No unfair baseline comparisons ✅
- Different econometric models (FE vs ITS) compared transparently ✅

---

### Section 3: Claim–Evidence 📋 — 🟢 OK (with m8 noted)

- All claims supported by tables/figures ✅
- "significantly" used only with statistical tests ✅
- Negative results reported honestly (COVID period p=0.663 NS) ✅
- SHAP interpreted as "predictive" not "causal" ✅
- No overclaiming from single observations ✅

---

### Section 4: Fact Checking ✅ — 🟡 (m2: minimum wage)

- Korea NHIS ~97% coverage ✅
- ~90% private hospital beds ✅
- KHIDI/HASPA description ✅
- Article 62 of Medical Service Act — standard citation ✅
- **Minimum wage ~30%: INCORRECT** (see m2) 🟡

---

### Section 5: Methodology 🔬 — 🟡 (m9: temporal CV)

- No data leakage in panel FE/ITS (same hospitals across time, proper panel design) ✅
- LPM justified over logit for short panel ✅
- Clustered standard errors at hospital level ✅
- SMOTE not applied, imbalance acknowledged ✅
- Random seed 42 specified ✅
- **Temporal CV not used for ML** (see m9) 🟡

---

### Section 6: Reference Verification 📚 — 🔴 (M1: park2024impact)

| Reference | Status | Verification |
|-----------|--------|-------------|
| bai2023changes | ✅ | JAMA Health Forum 2023, confirmed via PubMed |
| kaufman2016rising | ✅ | J Rural Health 2016, 32(1):35-43, confirmed |
| khullar2020covid | ✅ | JAMA 2020, 323(21):2127-2128, confirmed |
| **park2024impact** | 🔴 | **WRONG AUTHORS (Lee J-H, not Park/Cho), WRONG pages (e39467 not e39340)** |
| wooldridge2010econometric | ✅ | MIT Press 2010, confirmed |
| angrist2009mostly | ✅ | Princeton 2009, confirmed |
| bernal2017interrupted | ✅ | IJE 2017, 46(1):348-355, confirmed |
| kornai1986soft | ✅ | Kyklos 1986, 39(1):3-30, confirmed |
| dafny2005hospital | ✅ | AER 2005, 95(5):1525-1547, confirmed |
| berwick2003eliminating | ✅ | JAMA 2012 (key says 2003, minor) |
| stensrud2022separable | ✅ | JASA 2022, but NOT CITED (unused, won't appear) |
| breiman2001random | ✅ | Classic, well-known |
| friedman2001greedy | ✅ | Classic, well-known |
| chen2016xgboost | ✅ | KDD 2016, well-known |
| lundberg2017unified | ✅ | NeurIPS 2017, well-known |
| altman1968financial | ✅ | J Finance 1968, classic |
| ohlson1980financial | ✅ | JAR 1980, classic |
| All others (statistical methods, WHO, OECD, etc.) | ✅ | Standard/institutional references |

Unused bib entries (won't appear in compiled paper): `stensrud2022separable`, `shleifer1998grabbing`, `mohri2018foundations`, `who2021covid` — not a problem, just cleanup candidates.

---

### Section 7: Logic Consistency 🧠 — 🟢 OK

- Introduction gap → Results address it ✅
- Story consistent: subsidies masked crisis → post-subsidy reveals truth ✅
- Limitations acknowledged and consistent with claims ✅
- All proposed analyses delivered ✅
- Four contributions in Intro all covered in Results ✅

---

### Section 8: Style ✍️ — 🟢 OK

**AI phrase check**:
- "delves into" → NOT FOUND ✅
- "it is worth noting" → NOT FOUND ✅
- "novel framework" → NOT FOUND ✅
- "comprehensive" → NOT FOUND in claims ✅
- "leveraging" → NOT FOUND ✅
- "emerged as" → NOT FOUND ✅
- "To the best of our knowledge" → NOT FOUND ✅

**Person consistency**: "We" used throughout ✅  
**Single-blind**: Author info correctly included ✅  
**Tone**: Professional, measured, policy-constructive ✅  
**"Subsidy Masking Effect"**: Appropriately neutral (improved from v1's "Subsidy Illusion") ✅

---

### Section 9: Pre-Submission Final ✅ — See Summary

- Sections 1–8: 1 Major, 11 Minor remaining
- Adversarial review (Section 17): completed below
- PDF compile: not tested in this environment (recommend manual check)
- IEEE format: generally compliant (see m3 for abstract length)

---

### Section 10: Reproducibility 🔁 — 🟢 OK

- Python 3.10, scikit-learn 1.3 specified ✅
- Seed = 42 specified ✅
- 5-fold CV, stratified ✅
- Hyperparameters: standard defaults, explicitly stated ✅
- Hardware: not specified but ML workload is trivial (100 trees, 825 samples) — acceptable

---

### Section 11: Contribution 🎯 — 🟢 OK

- **So what?**: Clear policy relevance — 69.1% of Korean hospitals in deficit ✅
- **Non-trivial**: Yes, the subsidy masking insight and the post-subsidy structural break are novel findings ✅
- **Active topic?**: Yes — Korean hospital financial crisis is ongoing (2024+), policy debate is live ✅
- **"First" claims**: None made — the paper claims "gap" rather than "first" ✅

---

### Section 12: AI Mistake Patterns 🤖 — 🟡 (m2)

- Fabricated numbers: None found (all cross-checked) ✅
- Causal vs correlation: Handled carefully (with m8 tension) ✅
- **Minimum wage 30%: WRONG** (see m2) 🟡
- Baseline fairness: N/A (no adversarial baseline setup) ✅
- Figure vs Table consistency: Consistent ✅

---

### Section 13: Journal Format 📏 — 🟡 (m3, m6, m7)

- IEEEtran template ✅
- Double column ✅
- **Abstract**: ~287 words, exceeds 250-word limit 🟡
- Keywords: 10 (at IEEE Access max, acceptable) ✅
- References: ~33 cited (sufficient) ✅
- Figures: 5 (appropriate) ✅
- Tables: 7 (appropriate) ✅
- Line numbers for review ✅
- booktabs tables ✅
- Figure captions self-contained ✅
- Author bios included ✅

---

### Section 14: Author Information 👤 — 🟢 OK

- Kim: Department of Software, Ajou University, Suwon 16499 ✅
- Kim email: yjkim0123@ajou.ac.kr ✅
- Kim ORCID: 0000-0003-4234-4883 ✅
- Sun: Department of Accounting, Hannam University, Daejeon 34430 ✅
- Sun email: belle@hnu.kr ✅
- Corresponding author marked ✅

---

### Section 15: Blinding 🕶️ — 🟢 OK

- IEEE Access = single-blind ✅
- Author info correctly included (not anonymized) ✅

---

### Section 16: Submission Format 📄 — 🟡 (m11)

- IEEE Access LaTeX template ✅
- Data Availability Statement ✅
- AI Declaration ✅
- CRediT author contributions ✅
- Acknowledgment section ✅
- **Code**: "upon reasonable request" 🟡 (see m11)
- Cover letter: not part of main.tex (prepare separately)
- Highlights: IEEE Access does not require ✅

---

### Section 17: Reviewer Simulation 🧑‍🔬

#### A. Motivation & Novelty

| Check | Status |
|-------|--------|
| Gap clearly defined? | 🟢 Post-subsidy trajectory (2022-2023) is genuinely understudied |
| Differentiation specific? | 🟢 Extends beyond 2021, adds panel FE + ITS + ML |
| Prior art overlap? | 🟢 No existing paper covers Korean hospitals 2019-2023 with this methodology |
| Contribution substantial? | 🟢 Findings are non-trivial and policy-relevant |

#### B. Experimental Design

| Check | Status |
|-------|--------|
| Cherry-picking? | 🟢 Non-significant results reported (p=0.663, p=0.543, etc.) |
| Hyperparameters justified? | 🟢 Standard defaults, explicitly stated |
| Data quantity sufficient? | 🟢 825 obs for <10 features, balanced panel |
| CV appropriate? | 🟡 Random CV with temporal feature (see m9) |
| Class imbalance? | 🟢 Addressed explicitly |
| Temporal leakage? | 🟡 Present in ML, mitigated by interpretability focus |
| Feature engineering bias? | 🟢 Ratio-based features, theory-motivated |

#### C. Result Interpretation

| Check | Status |
|-------|--------|
| Overclaiming? | 🟢 Measured language, appropriate hedging |
| Fair baselines? | 🟢 Standard ML models |
| Negative results reported? | 🟢 Multiple NS results prominently reported |
| Causal vs correlation? | 🟡 Some tension (see m8) but generally careful |
| Generalization? | 🟢 Hedged to Korean context |
| p-hacking? | 🟢 All models reported, not selected |

#### D. Writing Quality

| Check | Status |
|-------|--------|
| Abstract accurate? | 🟢 All numbers match body |
| Figures self-explanatory? | 🟢 Captions are self-contained |
| Related work fair? | 🟢 Balanced coverage |
| Limitations honest? | 🟢 Five concrete limitations |
| Paper length? | 🟢 Appropriate for IEEE Access |
| English quality? | 🟢 Excellent, no grammar issues |
| AI phrases? | 🟢 None found |

#### E. Reproducibility & Ethics

| Check | Status |
|-------|--------|
| Code availability? | 🟡 "Upon request" — weakest form |
| Environment specified? | 🟢 Python 3.10, scikit-learn 1.3, seed 42 |
| AI use declared? | 🟢 Yes |
| Ethics/IRB? | 🟢 N/A — public financial data |
| Data license? | 🟢 Public government disclosure |

#### Reviewer Verdict

**If I were R1**: Minor Revision (assuming M1 is fixed)

**Likely reviewer concerns** (in priority order):
1. ⚠️ The park2024impact reference (if caught by a Korean healthcare reviewer — likely)
2. The paper's scope is primarily descriptive + associational. Reviewers may push for stronger causal identification (e.g., diff-in-diff around specific policy changes). The ITS partially addresses this.
3. The ML section is competent but not the paper's strength — the value is in the descriptive and econometric findings. Some reviewers may see ML as bolted on.
4. Only 5 years of data (T=5) limits the power of panel methods. The paper acknowledges this implicitly by choosing LPM over FE logit.
5. External validity: results specific to Korean regulated healthcare market.

**Strengths a reviewer would note**:
- Rich, complete panel data (no survivorship bias, balanced panel)
- Transparent about limitations
- Multi-method triangulation (descriptive → counterfactual → FE → ITS → ML)
- Policy-relevant, timely topic
- Clean, professional writing

---

## ACTION ITEMS (Priority Order)

### Must Fix Before Submission
1. **🔴 M1**: Fix `park2024impact` → correct author (Lee J-H), correct pages (e39467), update all in-text citations

### Should Fix Before Submission
2. **🟡 m1**: Fix "4.5" → "5.0" percentage point in ITS discussion
3. **🟡 m2**: Fix minimum wage claim from ~30% to ~15% (or adjust timeframe)
4. **🟡 m3**: Trim abstract to ≤250 words
5. **🟡 m5**: Rename ITS Model D → Model C (or add footnote)
6. **🟡 m7**: Bold RF's AUC in Table VI

### Nice to Fix
7. **🟡 m4**: Add rounding footnote to cost decomposition table
8. **🟡 m6**: Report or explain missing accuracy values
9. **🟡 m8**: Soften Limitations language re: "descriptive and correlational"
10. **🟡 m9**: Add sentence about temporal CV vs random CV
11. **🟡 m10**: Rename berwick bib key (cosmetic)
12. **🟡 m11**: Consider code repository

---

*Report generated 2026-02-25 by automated checklist verification against PAPER_CHECKLIST.md (17 sections).*
