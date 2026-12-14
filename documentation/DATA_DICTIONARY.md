# Data Dictionary — Private Credit & Portfolio Risk Intelligence

## 1. Dataset Overview

| Attribute | Description |
|---|---|
| Dataset | portfolio_snapshot.csv |
| Database | PostgreSQL |
| Power BI Table | Fact_Portfolio |
| Total Records | 1,000 |
| Source Columns | 27 |
| Unique Borrowers | 500 |
| Sectors | 8 |
| Countries | 10 |
| Regions | 3 |
| Reporting Date | 31 December 2024 |
| Currency | USD |
| Data Classification | Synthetic |
| Data Granularity | One record per loan |
| Primary Identifier | loan_id |

## 2. Portfolio Data Dictionary

| Column Name | Data Type | Description |
|---|---|---|
| loan_id | Integer | Unique identifier assigned to each loan. |
| borrower_id | Integer | Identifier associated with each borrower. |
| company_name | Text | Simulated borrower company name. |
| sector | Text | Broad economic sector of the borrower. |
| industry | Text | Specific industry classification within a sector. |
| country | Text | Country associated with the borrower. |
| region | Text | Geographical region associated with the borrower. |
| credit_rating | Text | Simulated borrower credit rating. |
| loan_type | Text | Classification of the lending instrument. |
| interest_type | Text | Classification of the loan's interest rate structure. |
| interest_rate | Decimal | Contractual interest rate associated with the loan. |
| origination_date | Date | Date on which the loan originated. |
| maturity_date | Date | Scheduled maturity date of the loan. |
| currency | Text | Currency denomination of the loan. |
| loan_amount | Decimal | Original loan principal amount in USD. |
| collateral_value | Decimal | Simulated monetary value of pledged collateral. |
| reporting_date | Date | Reference date for portfolio measurement. |
| principal_repaid | Decimal | Cumulative principal repayments recorded. |
| interest_received | Decimal | Cumulative interest income received. |
| outstanding_exposure | Decimal | Remaining outstanding loan principal. |
| base_pd | Decimal | Initial estimated probability of default before risk adjustments. |
| lgd | Decimal | Estimated proportion of exposure lost in the event of default. |
| overdue_payments | Integer | Number of overdue payments recorded for the loan. |
| pd | Decimal | Adjusted estimated probability of default. |
| expected_credit_loss | Decimal | Estimated credit loss based on exposure, PD and LGD. |
| risk_category | Text | Assigned credit risk classification. |
| watchlist_flag | Boolean | Indicator identifying loans requiring watchlist monitoring. |

## 3. Derived Power BI Column

| Column Name | Data Type | Description |
|---|---|---|
| Monitoring Priority | Text | Rule-based classification used to prioritise credit monitoring activities. |

### Monitoring Priority Classification

| Priority | Classification Rule | Loan Count |
|---|---|---:|
| Critical | Very High risk | 243 |
| Elevated | High risk | 295 |
| Review | Watchlist loans not already classified as Critical or Elevated | 20 |
| Routine | All remaining loans | 442 |
| Total | Complete portfolio | 1,000 |

Classification rules are applied sequentially to ensure mutually exclusive monitoring categories.

## 4. Credit Risk Categories

| Risk Category | Loan Count | Portfolio Share |
|---|---:|---:|
| Low | 312 | 31.20% |
| Medium | 150 | 15.00% |
| High | 295 | 29.50% |
| Very High | 243 | 24.30% |
| Total | 1,000 | 100.00% |

## 5. Model Performance Dataset

| Attribute | Description |
|---|---|
| Dataset | model_performance_metrics.csv |
| Power BI Table | Model_Performance |
| Records | 15 |
| Columns | 2 |
| Purpose | Exploratory predictive model evaluation |

| Column | Data Type | Description |
|---|---|---|
| metric | Text | Name of the model evaluation metric. |
| value | Decimal | Numerical result associated with the metric. |

### Model Evaluation Metrics

| Metric | Value |
|---|---:|
| testing_records | 171 |
| classification_threshold | 0.50 |
| accuracy | 0.935673 |
| precision | 0 |
| recall | 0 |
| specificity | 1 |
| f1_score | 0 |
| balanced_accuracy | 0.50 |
| roc_auc | 0.490057 |
| brier_score | 0.062082 |
| baseline_accuracy | 0.935673 |
| true_positives | 0 |
| true_negatives | 160 |
| false_positives | 0 |
| false_negatives | 11 |

## 6. Supporting Power BI Tables

| Table | Purpose |
|---|---|
| Actual_Class | Provides actual missed-payment outcome labels for the confusion matrix. |
| Predicted_Class | Provides predicted missed-payment outcome labels for the confusion matrix. |

These tables are intentionally disconnected and support measure-driven model evaluation.

## 7. Data Quality and Validation

The portfolio dataset was assessed using the following validation controls:

- Loan identifier uniqueness.
- Missing value detection.
- Data type consistency.
- Portfolio record count verification.
- Financial metric reconciliation.
- SQL and Python output comparison.
- Power BI KPI reconciliation.
- Data source refresh and portability testing.

The portfolio snapshot contains 1,000 unique loan records, with no missing values or duplicate loan identifiers identified during the Python data quality audit.

## 8. Data Governance and Limitations

- All borrower identities and financial records are synthetic.
- Monetary portfolio values are denominated in USD.
- Probability of default and loss given default are simulated risk parameters.
- Credit risk classifications are illustrative rather than externally validated ratings.
- The predictive model targets missed payments rather than confirmed borrower defaults.
- The predictive model is not approved for deployment.
- No confidential institutional or customer information is represented.
- The dataset is intended exclusively for educational and portfolio demonstration purposes.