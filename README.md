# VulnPulse

**Forecasting and prioritizing exploited software vulnerabilities with public U.S. government data**

**Status:** In progress (5 of 10 steps complete)

## The problem
Many new software weaknesses are published every day, and security teams cannot fix them all at once. This project asks two questions:
1. How many exploited weaknesses may be added to the U.S. government list next month?
2. Which new weaknesses are most likely to be exploited, and should be fixed first?

## Data
- **CISA KEV** (Cybersecurity and Infrastructure Security Agency, Known Exploited Vulnerabilities): weaknesses that attackers have really used
- **NVD** (National Vulnerability Database): details of published weaknesses (to be added)

## Progress

**Part A: Forecast the monthly count**
- [x] Step 1: Load the KEV list
- [x] Step 2: Count new weaknesses per month
- [x] Step 3: Check unusual peaks and choose a fair time period
- [x] Step 4: Build a simple baseline forecast
- [x] Step 5: Test machine learning models against the baseline

**Part B: Decide what to fix first**
- [ ] Step 6: Add NVD details for each weakness
- [ ] Step 7: Train a model to rank weaknesses by risk
- [ ] Step 8: Explain why the model gives each ranking

**Part C: Share the work**
- [ ] Step 9: Build a small demo app
- [ ] Step 10: Write the final results, limitations, and a short paper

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

## Validation
Models will be trained on past data and tested only on later data, so that future information does not leak into training.

## Author
Sarat Chandra Vammi | vammisarat@gmail.com
