# VulnPulse: Ranking Published Software Vulnerabilities by Risk of Attack Using Public Data

**Sarat Chandra Vammi** | December 2026 | Working paper, not peer reviewed

## Abstract
Security teams cannot fix every published vulnerability at once. This study tests whether public data can help them choose what to fix first. A logistic regression model was trained on 94,748 vulnerabilities and tested on 67,796 later ones. When only 1,000 could be fixed, the model included 35 of 119 attacked vulnerabilities, compared with 13 using severity score alone. The advantage almost disappeared at 5,000. The model still missed most attacked vulnerabilities.

## 1. Problem
A severity score describes how serious a vulnerability is, not how likely it is to be attacked. This study asks two questions:
1. Can the monthly number of new entries in the KEV list be forecast?
2. Can new vulnerabilities be ranked by their chance of entering KEV within 90 days?

## 2. Related work
The Exploit Prediction Scoring System (EPSS) already estimates the probability of attack using many data sources [1, 2]. Yavas, Chen and Kadlec forecast the daily number of vulnerability disclosures using time-ordered testing [3]. VulnPulse is a smaller study that uses only two free public sources and simple models.

## 3. Data
- **KEV:** 1,867 known exploited vulnerabilities from CISA, version 2026.12.23 [4].
- **NVD:** 230,722 vulnerabilities with 2023 to 2026 CVE IDs, downloaded in December 2026 [5].

## 4. Method
**Forecasting:** Three simple rules, linear regression and random forest predicted one month ahead, from December 2025 to November 2026. Each prediction used earlier months only.

**Ranking:** Logistic regression used severity details and description words. Training used vulnerabilities published before October 2025. Testing used those published from January to 23 September 2026. A three-month gap kept training answers separate from the test period. Vulnerabilities already in KEV when published were removed.

**Leakage check:** Sentences that directly mentioned known attacks were removed, and the model was trained again.

## 5. Results
**Forecasting (average error per month):** 3-month average 6.1, linear regression 7.3, random forest 7.9. The simple average was best.

**Ranking (attacked vulnerabilities found, out of 119):**

| Number fixed | Severity score alone | Model |
|---|---|---|
| 100 | 2 | 13 |
| 500 | 13 | 24 |
| 1,000 | 13 | 35 |
| 5,000 | 58 | 61 |

## 6. Limitations
- At 1,000 fixes, the model missed 84 of 119 attacked vulnerabilities.
- KEV contains known attacks only, so some attacked vulnerabilities may be missing.
- NVD records can change after publication, so some later information may remain.
- Only one test period was used, with a small number of attacked cases.
- The model was not compared with EPSS.

## 7. Next steps
1. Compare the model with EPSS scores from each vulnerability's publication date.
2. Test it on several time periods.
3. Use NVD records as they were on the publication date.

## References
1. Jacobs et al. (2021). Exploit Prediction Scoring System (EPSS). https://doi.org/10.1145/3436242
2. FIRST. How EPSS Works. https://www.first.org/epss/how-it-works
3. Yavas, Chen and Kadlec (2026). Cross-Domain Machine Learning for Forecasting Daily Software Vulnerability Disclosures. https://doi.org/10.1109/AIRC69745.2026.11631320
4. CISA. Known Exploited Vulnerabilities Catalog. https://www.cisa.gov/known-exploited-vulnerabilities-catalog
5. NIST. National Vulnerability Database. https://nvd.nist.gov
