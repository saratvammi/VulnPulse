# VulnPulse

**Forecasting and prioritizing exploited software vulnerabilities with public U.S. government data**

**Status:** First version complete (10 of 10 steps) | [Read the short paper](paper.md)

**Live demo:** [vulnpulse-sarat.streamlit.app](https://vulnpulse-sarat.streamlit.app) 

## The problem
Many new software weaknesses are published every day, and security teams cannot fix them all at once. This project asks two questions:
1. How many exploited weaknesses may be added to the U.S. government list next month?
2. Which new weaknesses are most likely to be exploited, and should be fixed first?

## Data
- **CISA KEV** (Cybersecurity and Infrastructure Security Agency, Known Exploited Vulnerabilities): weaknesses that attackers have really used
- **NVD** (National Vulnerability Database): details of 230,722 published weaknesses with 2023 to 2026 CVE IDs

## Progress

**Part A: Forecast the monthly count**
- [x] Step 1: Load the KEV list
- [x] Step 2: Count new weaknesses per month
- [x] Step 3: Check unusual peaks and choose a fair time period
- [x] Step 4: Build a simple baseline forecast
- [x] Step 5: Test machine learning models against the baseline

**Part B: Decide what to fix first**
- [x] Step 6: Add NVD details for each weakness
- [x] Step 7: Train a model to rank weaknesses by risk
- [x] Step 8: Explain why the model gives each ranking

**Part C: Share the work**
- [x] Step 9: Build a small demo app
- [x] Step 10: Write the final results, limitations, and a short paper

## Finding so far
The peaks in November 2021 and March 2022 mostly do not show new attacks. In November 2021, 287 of 291 entries were added on one day, when the list began. In March 2022, about 94% had a CVE ID from an earlier year. Forecasting therefore uses January 2023 to November 2026.

## Part A results
Test period: December 2025 to November 2026, predicting one month ahead.
| Method | Average error (weaknesses per month) |
|---|---|
| 3-month average (baseline) | **6.1** |
| Linear regression | 7.3 |
| Random forest | 7.9 |

The simple baseline performed best. Likely reasons are the small number of training months and the rise in late 2026. The test covers only 12 months, so these results are early findings.

## Part B results
**Question:** Will a weakness be added to KEV within 90 days after it is published?

- **Training:** 94,748 weaknesses published before October 2025 (229 attacked)
- **Test:** 67,796 weaknesses published January to 23 September 2026 (119 attacked)

Attacked weaknesses found when a team can fix only a fixed number:

| Number fixed | Severity score alone | Model |
|---|---|---|
| 100 | 2 | **13** |
| 500 | 13 | **24** |
| 1,000 | 13 | **35** |
| 5,000 | 58 | **61** |

The model uses logistic regression with severity details and description words. These results are after removing sentences that directly mention known attacks. The advantage is largest for short lists and almost disappears at 5,000.

## Part C results
- **Demo app:** [Try VulnPulse](https://vulnpulse-sarat.streamlit.app). Enter the details of a published weakness to see how it ranks against the 2026 test weaknesses. The rank is not the probability of an attack.
- **Short paper:** [Read the paper](paper.md). It explains the method, results, limitations, and next steps. It is not peer reviewed.

## Final results
1. **Forecasting:** The simple 3-month average (error 6.1) performed better than linear regression (7.3) and random forest (7.9).
2. **Ranking:** With 1,000 fixes, the model found 35 of 119 attacked weaknesses. The severity score alone found 13.
3. **Main lesson:** In this test, machine learning did not improve the monthly forecast, but it helped choose what to fix first when a team could fix only a few weaknesses.
4. **Next step:** Compare the model with EPSS (Exploit Prediction Scoring System), an existing system that estimates the chance of attack.

## Limitations
- The model still misses most attacked weaknesses: 84 of 119 at 1,000 fixes.
- KEV lists known attacks only, so some attacked weaknesses may be missing.
- NVD records can be edited after publication, so some later information may remain.
- Some words the model uses, such as "2025", may not help with future weaknesses.
- The model was tested on one time period only.

## Validation
Models were trained on past data and tested only on later data. This helps stop future information from entering the training.

## Author
Sarat Chandra Vammi | vammisarat@gmail.com
