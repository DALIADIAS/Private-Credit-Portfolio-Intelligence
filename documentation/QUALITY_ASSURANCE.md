# Quality Assurance Report — Private Credit & Portfolio Risk Intelligence

## 1. Executive Summary

This document records the quality assurance procedures, financial reconciliation checks, data quality assessments, technical validation and model governance activities performed throughout the Private Credit & Portfolio Risk Intelligence project.

The objective is to demonstrate analytical accuracy, methodological consistency, transparency and responsible financial reporting across PostgreSQL, Python and Power BI.

## 2. Validation Scope

The quality assurance framework covers:

- Database architecture and SQL definitions.
- Data completeness and identifier uniqueness.
- Financial calculation accuracy.
- Cross-platform reconciliation.
- Economic stress testing.
- Predictive model evaluation.
- Dashboard functionality.
- Data source portability.
- Python environment and dependency validation.
- Database credential security.
- Technical documentation.

## 3. Portfolio Data Quality Assessment

| Validation Metric | Result |
|---|---:|
| Total Portfolio Records | 1,000 |
| Unique Loan Identifiers | 1,000 |
| Unique Borrowers | 500 |
| Source Columns | 27 |
| Economic Sectors | 8 |
| Countries | 10 |
| Geographical Regions | 3 |
| Missing Values | 0 |
| Duplicate Loan Identifiers | 0 |

The portfolio snapshot passed the established Python data quality audit.

The underlying records are synthetic. Data quality results demonstrate internal dataset consistency rather than real-world financial data accuracy.

## 4. PostgreSQL Database Validation

| Database Component | Result |
|---|---|
| PostgreSQL Version | 18.7 |
| Database Tables | 6 |
| Analytical SQL Views | 9 |
| Schema Export | Completed |
| Readable SQL Format | Verified |
| Selected Primary Key Constraints | Verified |
| Selected Unique Constraints | Verified |
| Portfolio Snapshot Definition | Verified |
| Borrower Financial Calculations | Verified |
| Machine Learning View Definition | Verified |
| Economic Stress Testing Definition | Verified |

The readable database schema was exported as:

`sql/01_database_schema.sql`

Selected SQL definitions were visually inspected.

Independent restoration and comprehensive schema verification remain outstanding.

## 5. SQL and Python Financial Reconciliation

Financial calculations were independently implemented using SQL and Python to identify inconsistencies between analytical platforms.

The reconciliation process included portfolio financial metrics and economic stress testing results.

| Validation Area | Result |
|---|---|
| Total Reconciliation Checks | 10 |
| Passed Checks | 10 |
| Failed Checks | 0 |
| Reconciliation Status | PASS |

Supporting evidence:

`outputs/sql_python_reconciliation.csv`

Monetary values were compared using the established rounding methodology to account for numerical precision differences.

## 6. Power BI KPI Validation

Fourteen portfolio performance indicators were compared against established reference values.

| KPI | Reference Value | Status |
|---|---:|---|
| Total Loans | 1,000 | PASS |
| Total Borrowers | 500 | PASS |
| Total Investment | $5,538,834,955.83 | PASS |
| Outstanding Exposure | $2,889,073,508.23 | PASS |
| Principal Recovered | $2,649,761,447.60 | PASS |
| Interest Income | $1,045,953,850.82 | PASS |
| Expected Credit Loss | $97,149,712.18 | PASS |
| Weighted Probability of Default | 6.67% | PASS |
| Weighted Interest Rate | 10.40% | PASS |
| Expected Loss Ratio | 3.36% | PASS |
| Capital Recovery Rate | 47.84% | PASS |
| Watchlist Loans | 558 | PASS |
| High and Very High Risk Loans | 538 | PASS |
| High Risk Exposure | $1,572,117,442.15 | PASS |

All 14 KPIs matched the established reference values at their displayed precision.

An additional hidden KPI validation page was retained within the Power BI report.

## 7. Economic Stress Testing Validation

| Scenario | Expected Credit Loss | Loss Ratio | Status |
|---|---:|---:|---|
| Baseline | $97.15M | 3.36% | PASS |
| Adverse | $174.63M | 6.04% | PASS |
| Severe | $339.24M | 11.74% | PASS |

The scenario assumptions were verified against selected SQL definitions.

Validation confirmed:

- Consistent PD multipliers.
- Consistent LGD adjustments.
- PD capped at 100%.
- LGD capped at 100%.
- Floating-rate interest shock logic.
- Consistency of displayed headline scenario results.

The scenarios represent illustrative financial sensitivity assumptions rather than calibrated economic forecasts.

## 8. Credit Risk and Monitoring Validation

### Credit Risk Classification

| Risk Category | Loan Count |
|---|---:|
| Low | 312 |
| Medium | 150 |
| High | 295 |
| Very High | 243 |
| Total | 1,000 |

### Credit Monitoring Classification

| Monitoring Priority | Loan Count |
|---|---:|
| Critical | 243 |
| Elevated | 295 |
| Review | 20 |
| Routine | 442 |
| Total | 1,000 |

The monitoring categories reconcile to the total portfolio loan count.

The credit monitoring register excludes routine cases and focuses on loans requiring additional attention.

## 9. Portfolio Concentration Validation

| Metric | Reference Result |
|---|---:|
| Top 10 Borrower Concentration | 3.61% |
| Borrower Herfindahl-Hirschman Index | 22.35 |

Borrower concentration is measured using aggregated outstanding exposure.

The concentration metrics are descriptive analytical measures rather than formal regulatory risk assessments.

## 10. Predictive Model Data Validation

| Validation Metric | Result |
|---|---:|
| Eligible Prediction Records | 835 |
| Excluded Loan Records | 165 |
| Unique Eligible Borrowers | 486 |
| Positive Target Cases | 77 |
| Negative Target Cases | 758 |
| Training Records | 664 |
| Testing Records | 171 |
| Borrower Overlap | 0 |

The predictive modelling process incorporated point-in-time historical feature construction and borrower-level dataset separation.

Feature standardisation parameters were calculated using training data only.

These controls address identified data leakage risks but do not constitute independent model certification.

## 11. Predictive Model Performance Validation

| Metric | Result |
|---|---:|
| Model Accuracy | 93.57% |
| Majority-Class Baseline Accuracy | 93.57% |
| Precision | 0.00% |
| Recall | 0.00% |
| Specificity | 100.00% |
| F1 Score | 0.000 |
| Balanced Accuracy | 50.00% |
| ROC-AUC | 0.490057 |
| Brier Score | 0.062082 |
| True Positives | 0 |
| True Negatives | 160 |
| False Positives | 0 |
| False Negatives | 11 |

### Model Governance Assessment

| Evaluation Criterion | Status |
|---|---|
| Holdout Evaluation Completed | PASS |
| Borrower Separation | PASS |
| Majority Baseline Outperformance | FAIL |
| Positive Case Identification | FAIL |
| Predictive Discrimination | FAIL |
| Operational Suitability | NOT ESTABLISHED |
| Deployment Approval | REJECTED |

The predictive model failed to demonstrate sufficient predictive capability.

The successful completion of the evaluation process must not be interpreted as successful model performance.

**Final Model Status: NOT APPROVED FOR DEPLOYMENT.**

## 12. Power BI Functional Validation

| Dashboard Component | Result |
|---|---|
| Executive Overview | Reviewed |
| Credit Risk | Reviewed |
| Concentration | Reviewed |
| Stress Testing | Reviewed |
| Credit Monitoring | Reviewed |
| Model Validation | Reviewed |
| Hidden KPI Validation Page | Retained |
| Page Navigation | Tested |
| Applicable Interactive Filters | Tested |
| Portfolio KPI Reconciliation | Passed |
| Model Performance Display | Verified |

Dashboard navigation was tested using the page navigation buttons.

Applicable sector and portfolio filters were tested during development and reset before saving.

A temporary concentration dashboard filtering issue was observed and subsequently cleared. Its underlying cause was not independently established.

Static analytical commentary should not be assumed to update dynamically when filters are applied.

## 13. Power BI Data Model Validation

The Power BI data model contains four tables:

- Fact_Portfolio
- Model_Performance
- Actual_Class
- Predicted_Class

The tables are intentionally disconnected.

The model performance tables operate independently of the portfolio financial dataset.

The confusion matrix uses measure-driven calculations with disconnected classification tables.

The absence of relationships was confirmed during development.

## 14. Data Source Portability Validation

The Power BI data sources were configured using a shared ProjectFolder parameter.

| Portability Check | Result |
|---|---|
| ProjectFolder Parameter | Created |
| Portfolio Source Parameterisation | Completed |
| Model Performance Source Parameterisation | Completed |
| Alternative Local Folder Test | Passed |
| Portfolio KPI Verification | Passed |
| Model Performance Verification | Passed |
| Original Folder Restoration | Completed |
| Final Refresh and Save | Confirmed |

The alternative directory test was performed on the original development computer.

Independent cross-computer compatibility has not been tested.

## 15. Python Environment Validation

| Component | Verified Version |
|---|---|
| Python | 3.13.17 |
| pandas | 3.1.2 |
| numpy | 2.5.5 |
| psycopg2-binary | 2.9.13 |
| matplotlib | 3.11.2 |

The environment validation script executed successfully.

The requirements.txt file was created and its four core package versions were verified.

The original scikit-learn and SQLAlchemy environment checks were removed because they were not required by the identified final analytical workflow.

Fresh-environment dependency installation remains untested.

## 16. Database Credential Review

The database connection sections of the following scripts were visually inspected:

| Python Script | Credential Review |
|---|---|
| 02_database_connection.py | PASS |
| 03_portfolio_data_extraction.py | PASS |
| 11_sql_python_reconciliation.py | PASS |
| 15_ml_dataset_extraction.py | PASS |

All four visible database connection sections use getpass for interactive password entry.

No hardcoded passwords were identified in the inspected sections.

The scripts use local PostgreSQL connection settings.

A complete repository-wide secret scan and security audit remain outstanding.

## 17. Supporting File Verification

| Component | Verified Count |
|---|---:|
| Python Scripts | 20 |
| PostgreSQL Tables | 6 |
| Analytical SQL Views | 9 |
| Supporting Data CSV Files | 6 |
| Visible Analytical Output CSV Files | 15 |
| Financial Visualisations | 5 |
| Saved Model JSON Files | 2 |
| Power BI Analytical Dashboard Pages | 6 |
| Hidden KPI Validation Pages | 1 |

Supporting filenames and file existence were verified during development.

File existence does not establish comprehensive content integrity or independent reproducibility.

## 18. Outstanding Validation Activities

The following activities have not yet been completed:

| Validation Activity | Status |
|---|---|
| Independent PostgreSQL Database Restoration | Not Tested |
| Fresh Python Environment Installation | Not Tested |
| Full Independent Workflow Execution | Not Tested |
| Cross-Computer Power BI Refresh | Not Tested |
| Comprehensive Source Code Audit | Incomplete |
| Repository-Wide Secret Scan | Completed - No Secrets Detected by Gitleaks |
| Public Repository Publication Review | Pending |
| Real-World Model Validation | Not Performed |
| Production Deployment Certification | Not Applicable |

These limitations must be retained in the public project documentation.

## 19. Overall Quality Assurance Assessment

The project has successfully completed the established financial reconciliation checks, portfolio KPI validation, selected SQL inspections, Python environment validation and local Power BI portability testing.

The analytical workflow demonstrates consistency across the development environment.

The exploratory predictive model failed its performance assessment and has been explicitly rejected for operational deployment.

The project remains an independent educational and professional portfolio demonstration.

It is not a production-ready credit risk platform.

## 20. Final Disclaimer

All underlying financial and borrower records are synthetic.

The validation procedures demonstrate internal analytical consistency rather than the accuracy of real-world investment forecasts or credit decisions.

The project does not establish compliance with regulatory accounting standards, institutional risk policies or production model governance requirements.

The findings must not be used for operational credit approval, live investment decisions, regulatory reporting or automated borrower classification.


## 21. Final Repository Security and Publication Review

**Review Date:** 15 December 2026

### 21.1 Automated Secret Detection

The Git repository was scanned using Gitleaks version 8.30.1 across the available Git commit history.

| Security Metric | Result |
|---|---|
| Commits Scanned | 7 |
| Data Scanned | Approximately 1.70 MB |
| Detected Secrets | 0 |
| Scan Duration | 507 milliseconds |
| Exit Code | 0 |
| Scan Status | PASS |

### 21.2 Confidentiality and Privacy Verification

| Verification Activity | Result |
|---|---|
| Restricted Filename Inspection | PASS |
| Interactive Database Password Handling | PASS |
| Historical Python Version Inspection | PASS |
| Git Author Email Privacy | PASS |
| Git Committer Email Privacy | PASS |
| Power BI Data Source Configuration | PASS |
| Generic ProjectFolder Parameter | PASS |
| Parameterised Power Query Source Paths | PASS |
| Automated Git History Secret Scan | PASS |
| Accessible PBIX Metadata Inspection | PASS |
| Complete Compressed Semantic Model Inspection | Not Completed |

### 21.3 Power BI Distribution Verification

The public preparation Power BI report was successfully downloaded from GitHub and opened in Power BI Desktop.

Executive Overview and Model Validation metrics were verified against the established reference results.

Interactive sector filtering was successfully tested.

These tests were performed within the existing development environment.

Independent cross-computer compatibility remains unverified.

### 21.4 Security Assessment Limitations

Automated secret detection does not guarantee the absence of all confidential information.

Accessible Power BI metadata was reviewed, but the proprietary compressed semantic model could not be fully inspected.

A comprehensive independent source code and security audit has not been performed.

### 21.5 Portfolio Publication Assessment

The project has completed the documented practical security and distribution checks.

The project is intended exclusively for educational and professional portfolio demonstration using synthetic financial data.

It is not certified for production deployment, regulatory reporting or operational investment decision-making.