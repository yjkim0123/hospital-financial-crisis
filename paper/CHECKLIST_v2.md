# CHECKLIST v2 — IEEE Access Paper Review (Post-Fix)

**Paper:** "An Explainable Machine Learning Framework for Organizational Financial Distress Detection: Evidence from Korean Hospital Panel Data"  
**Authors:** Yongjun Kim, Eun Jung Sun (corresponding)  
**Date:** 2026-04-02  
**Base:** CHECKLIST_FINAL.md (2026-03-31) — 3 fixes applied, re-verified

---

## Fix Verification (3 items from 2026-04-02 수정)

### Fix 1: Line 507 "Random Forest (0.831)" 잔존 문장
**Status: ✅ FIXED**

이전: Line 507에 "Random Forest (0.831) performs comparably"라는 잘못된 수치(실제 0.850)와 잔존 문장이 존재.  
현재: 해당 문장 완전 삭제됨. Line 506은 "Under the primary Group K-Fold protocol, Random Forest achieves the highest AUC (0.850), closely followed by Gradient Boosting (0.843) and XGBoost (0.840)."로 올바르게 기술. `grep -n "0.831" main_access.tex` 결과 없음 — 완전히 제거됨.

### Fix 2: Lines 509-510 중복 LR outperform 문장
**Status: ✅ FIXED**

이전: "All three ensemble methods significantly outperform LR (p<0.001)" 후 "However, all three ensemble methods significantly outperform LR (p<0.01)"이 중복 존재.  
현재: 단일 문장으로 통합 — "All three ensemble methods significantly outperform Logistic Regression ($p < 0.001$), confirming that the ensemble advantage is robust rather than attributable to sampling variability." `grep -n "However.*outperform" main_access.tex` 결과 없음.

### Fix 3: chen2023explainable → Garg et al. 2024
**Status: ⚠️ PARTIALLY FIXED (2개 잔존 문제)**

이전: chen2023explainable이 "Huimin Chen et al." 가짜 논문으로 되어 있었음.  
현재: refs.bib에서 저자가 `Garg, Abhishek and Goel, Priya and Sharma, Ashish`로 교체됨. 제목 "Explainable artificial intelligence (XAI) in finance: a systematic literature review", 저널 Artificial Intelligence Review, vol.57, no.216, pp.1-80.  
본문 line 147에서 `Garg et al.~\cite{chen2023explainable}`로 올바르게 참조.  
Springer에서 실제 논문 확인됨 (doi: 10.1007/s10462-024-10854-8).

**⚠️ 잔존 문제 A:** `publisher={IEEE}` → 실제 Springer 출판. `publisher={Springer}`로 수정 필요.  
**⚠️ 잔존 문제 B:** `year={2023}` → Springer 기준 실제 출판은 2024년 7월. (online first가 2023일 수 있으나 확인 필요)  
**⚠️ 잔존 문제 C:** bib key가 `chen2023explainable`로 남아있음 — 기능상 문제는 없으나 `garg2024explainable`로 변경하면 가독성 향상.

---

## 전체 항목 재검증

### 1. Title/Abstract ↔ 본문 일치
**Status: ✅ PASS**

제목과 초록의 모든 주장이 본문과 일치:
- 4-stage framework ✅
- 165 hospitals, 825 observations, 2019-2023 ✅
- 236 line items ✅
- 11 features ✅
- RF AUC 0.850, GB 0.843, XGB 0.840, LR 0.776 ✅
- Temporal AUC 0.780 ✅
- Material SHAP 0.777, Labor 0.729 ✅
- 57.5 pp gap ✅
- 28.9 pp (p<0.001) ✅

### 2. 테이블/피규어 참조
**Status: ✅ PASS**

| Label | Type | 본문 참조 |
|-------|------|-----------|
| `tab:panel_summary` | Table | ✅ |
| `tab:financial_trajectory` | Table | ✅ |
| `tab:cost_decomposition` | Table | ✅ |
| `tab:features` | Table | ✅ |
| `tab:ml_results` | Table | ✅ |
| `tab:subsidy` | Table | ✅ |
| `tab:subgroup` | Table | ✅ |
| `tab:fe_results` | Table* | ✅ |
| `tab:its_results` | Table* | ✅ |
| `fig:shap_bar` | Figure | ✅ |
| `fig:shap_summary` | Figure | ✅ |
| `fig:counterfactual` | Figure | ✅ |
| `fig:subgroup` | Figure | ✅ |

### 3. 숫자 일관성 (Abstract ↔ Body ↔ Tables)
**Status: ⚠️ NEW ISSUE FOUND**

| 항목 | Abstract | Body | Table | 일치? |
|------|----------|------|-------|-------|
| RF AUC (Group K-Fold) | 0.850 | 0.850 (L506) | 0.850 (tab:ml_results) | ✅ |
| GB AUC (Group K-Fold) | 0.843 | 0.843 (L506) | 0.843 | ✅ |
| XGB AUC | 0.840 | 0.840 (L506) | 0.840 | ✅ |
| LR AUC | 0.776 | 0.776 (L506) | 0.776 | ✅ |
| Temporal AUC | 0.780 | 0.780 (L512) | 0.780 | ✅ |
| Material SHAP | 0.777 | 0.777 (L538) | — | ✅ |
| Labor SHAP | 0.729 | 0.729 (L538) | — | ✅ |
| 57.5 pp gap | 57.5 | 57.5 (L604) | 57.5 (tab:subsidy) | ✅ |
| 28.9 pp | 28.9 | 0.2894 (tab:fe_results) | — | ✅ |

**🔴 NEW BUG — ΔAUC 계산 불일치 (Lines 510, 770):**

본문 두 곳에서 ΔAUC = -0.017 (2.0%) 주장:
- L510: "The performance gap between Group K-Fold (AUC = 0.850) and random CV (0.857)... $\Delta$AUC = $-$0.017"
- L770: "The 0.017 AUC gap between random CV (0.857) and Group K-Fold (0.850)... 2.0%"

**문제:** 0.850은 RF(Group K-Fold), 0.857은 GB(Random CV) — **다른 모델** 비교!
- 같은 모델 비교 시: RF 0.860-0.850 = **0.010** | GB 0.857-0.843 = **0.014**
- 어느 쪽이든 0.017이 아님
- "2.0%" 주장도 재계산 필요 (0.010/0.850 = 1.2% 또는 0.014/0.843 = 1.7%)

**수정 방안:** 같은 모델(예: GB) 기준으로 통일 → "ΔAUC = -0.014 (1.7%)" 또는 RF 기준 "ΔAUC = -0.010 (1.2%)"

### 4. DeLong Test 값
**Status: ✅ PASS**

| 비교 | z | p | 확인 |
|------|---|---|------|
| XGB vs GB | -0.904 | 0.366 | ✅ |
| RF vs XGB | -2.507 | 0.012 | ✅ |
| RF vs GB | -2.178 | 0.029 | ✅ |
| Ensemble vs LR | — | p<0.001 | ✅ |

### 5. \ref{} / \cite{} 매칭
**Status: ✅ PASS**

- 34 cite keys used in tex = 34 entries in refs.bib (완전 1:1 매칭)
- 모든 \label{} ↔ \ref{} 정상 해결

### 6. 통계 검정 p-value
**Status: ✅ PASS**

모든 통계적 주장에 p-value 기재:
- McNemar test: p = 4.91×10⁻¹¹ ✅
- Wilcoxon: p < 0.001 ✅
- DeLong tests (4건): 모두 ✅
- χ² tests (2건): 0.0004, 0.3265 ✅
- Kruskal-Wallis: p = 0.0002 ✅
- FE regression coefficients: 모두 ✅
- ITS coefficients: 모두 ✅
- Logistic regression marginal effect: p = 0.002 ✅

### 7. 재현성 정보
**Status: ✅ PASS**

- Python 3.10, scikit-learn 1.3, XGBoost 2.0, SHAP 0.43, statsmodels 0.14 ✅
- Random seed = 42 ✅
- Default hyperparameters (no grid search) ✅
- GitHub repo: `https://github.com/yjkim0123/hospital-financial-crisis` ✅

### 8. 저자 정보
**Status: ⚠️ SUN'S ORCID MISSING (기존 이슈)**

- Kim: Ajou Univ, yjkim0123@ajou.ac.kr, ORCID 0000-0003-4234-4883 ✅
- Sun: Hannam Univ, belle@hnu.kr ✅
- Sun ORCID: ❌ TODO comment 잔존 (L39)

### 9. IEEE Access 포맷
**Status: ✅ PASS**

- `\documentclass{ieeeaccess}` ✅
- `\EOD` ✅
- `\markboth` ✅
- `\IEEEPARstart` ✅
- `\IEEEkeywords` ✅
- `\IEEEbiography` (2인) ✅
- Required packages ✅

### 10. 필수 선언문
**Status: ✅ PASS**

- Conflict of Interest ✅
- Funding ✅
- Data Availability Statement ✅
- Declaration of Generative AI Use ✅
- Author Contributions (CRediT) ✅
- Acknowledgment ✅

### 11. 참고문헌 품질
**Status: ⚠️ 3 MINOR ISSUES**

| Key | 문제 | 심각도 |
|-----|------|--------|
| `chen2023explainable` | `publisher={IEEE}` → `{Springer}` 수정 필요 | 🟡 |
| `chen2023explainable` | `year={2023}` → `{2024}` 확인 필요 (Springer 기준 2024.07 출판) | 🟡 |
| `ribeiro2016why` | `@article` + `journal=` 사용 중 → KDD 컨퍼런스이므로 `@inproceedings` + `booktitle=` 권장 | 🟢 |
| `hcfmupdates2023` | 기관 보고서 — vague하지만 허용 범위 | 🟢 |

---

## 🔴 새로 발견된 이슈 요약

| # | 이슈 | 심각도 | 위치 |
|---|------|--------|------|
| **NEW-1** | **ΔAUC = -0.017 (2.0%) 계산 오류** — 다른 모델 간 비교 + 산술 불일치 | 🔴 Critical | L510, L770 |
| **NEW-2** | chen2023explainable: `publisher={IEEE}` → `{Springer}` | 🟡 Medium | refs.bib L309 |
| **NEW-3** | chen2023explainable: `year={2023}` → 실제 2024 출판 가능성 | 🟡 Medium | refs.bib L307 |
| **KNOWN** | Sun's ORCID TODO 잔존 | 🟡 Medium | L39 |
| **LOW** | ribeiro2016why: @article → @inproceedings 권장 | 🟢 Low | refs.bib L229 |
| **LOW** | "XML" 약어가 eXtensible Markup Language와 혼동 가능 | 🟢 Low | L46, L82, L93, L106 |

---

## ✅ 이전 체크리스트 이슈 처리 현황

| 이전 이슈 | 현재 상태 |
|-----------|-----------|
| Line 507 "RF 0.831" 오류 | ✅ Fixed |
| Lines 509-510 중복 문장 | ✅ Fixed |
| chen2023explainable 가짜 논문 | ✅ Fixed (잔존 publisher/year minor) |
| Sun's ORCID | ⏳ 아직 TODO |
| hcfmupdates2023 vague 참조 | 🟢 Low priority, 유지 |
| Table overflow warnings | 🟢 PDF 확인 필요 |

---

## 최종 판정

**이전 대비 크게 개선됨.** 3개 주요 버그 중 핵심 2개 완전 해결, 1개 대부분 해결(잔존 minor).

**제출 전 반드시 수정:** ΔAUC 계산 (NEW-1)  
**제출 전 수정 권장:** publisher/year in bib (NEW-2, NEW-3), Sun's ORCID  
**나머지:** 리뷰어 코멘트 반영 시 함께 처리 가능
