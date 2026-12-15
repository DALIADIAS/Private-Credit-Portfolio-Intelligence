# Reproducibility Guide — Private Credit & Portfolio Risk Intelligence

## 1. Purpose

This document describes the technical environment, database architecture, execution sequence, analytical dependencies and supporting files required to reproduce the Private Credit & Portfolio Risk Intelligence project.

The project integrates PostgreSQL, SQL, Python and Power BI into a structured financial analytics workflow.

## 2. Development Environment

| Component | Verified Development Version |
|---|---|
| Operating System | Windows 11 |
| Python | 3.13.17 |
| PostgreSQL | 18.7 |
| Database Administration | pgAdmin 4 |
| Business Intelligence | Power BI Desktop |
| pandas | 3.1.2 |
| numpy | 2.5.5 |
| psycopg2-binary | 2.9.13 |
| matplotlib | 3.11.2 |

The final predictive modelling implementation uses NumPy rather than scikit-learn.

## 3. Project Directory Structure


```text
Private-Credit-Portfolio-Intelligence/
    data/
    documentation/
    models/
    outputs/
    powerbi/
    python/
    screenshots/
    sql/
    .gitignore
    requirements.txt
    README.md
```

The local virtual environment and full project backup archive are excluded from public distribution.

## 4. Python Environment Setup

Open Windows Command Prompt in the project root directory.

Create a new virtual environment:


```cmd
python -m venv .venv
```

Activate the environment:


```cmd
.venv\Scripts\activate
```

Install the required dependencies:


```cmd
python -m pip install -r requirements.txt
```

The requirements file contains:


```text
pandas==3.1.2
numpy==2.5.5
psycopg2-binary==2.9.13
matplotlib==3.11.2
```

Validate the environment:


```cmd
python python\01_environment_check.py
```

Expected result:


```text
ENVIRONMENT VALIDATION PASSED
```

## 5. PostgreSQL Database Architecture

Database name: private_credit_intelligence

Schema: public

### Database Tables

| Table | Analytical Purpose |
|---|---|
| borrowers | Borrower information |
| borrower_financials | Borrower financial statements and indicators |
| loans | Loan-level investment records |
| repayments | Historical repayment transactions |
| credit_risk_assessments | Credit risk assessment records |
| economic_indicators | Economic indicator records |

### Analytical SQL Views

| View | Purpose |
|---|---|
| vw_borrower_financial_health | Borrower financial ratios |
| vw_credit_risk_snapshot | Credit risk assessment |
| vw_executive_kpis | Executive financial metrics |
| vw_geographic_exposure | Geographical exposure analysis |
| vw_ml_prediction_dataset | Predictive modelling dataset |
| vw_portfolio_snapshot | Consolidated portfolio data |
| vw_repayment_performance | Repayment performance analysis |
| vw_sector_exposure | Sector-level exposure analysis |
| vw_stress_testing | Economic stress scenario calculations |

## 6. Database Schema Export

The readable PostgreSQL schema is located at:

`sql/01_database_schema.sql`

The schema was exported using pgAdmin with the following configuration:

- Plain SQL format.
- UTF-8 encoding.
- Schema-only export.
- Original ownership assignments excluded.
- Original privileges excluded.
- Tablespace assignments excluded.
- Database creation and deletion options disabled.

The export contains database object definitions and analytical SQL logic.

The schema-only export does not contain the underlying table records.

### Database Restoration

A separate PostgreSQL database backup was retained during development.

For full database reproduction, an authorised and reviewed data-containing backup or equivalent synthetic source data is required.

The backup restoration process should be performed against a new, empty database rather than the original development database.

The schema-only export can be executed using a compatible PostgreSQL psql client against an empty database. It includes PostgreSQL dump-specific commands.

Do not execute the schema export on a database already populated through a complete backup restoration.

Independent database restoration has not yet been verified.

## 7. Database Connection Configuration

The development scripts use the following local connection settings:

| Parameter | Value |
|---|---|
| Host | localhost |
| Port | 5432 |
| Database | private_credit_intelligence |
| User | postgres |

Database passwords are requested interactively using Python's getpass function.

Users must provide their own PostgreSQL password.

The connection parameters may require adjustment for different local database configurations.

The postgres account is used for the local educational environment. A dedicated least-privilege database account would be preferable for production applications.

## 8. Python Execution Sequence

Execute the following scripts from the project root directory after configuring the database and Python environment.

### Phase 1 — Environment and Data Engineering


```cmd
python python\01_environment_check.py
python python\02_database_connection.py
python python\03_portfolio_data_extraction.py
python python\04_data_quality_audit.py
```

Objectives:

- Validate Python dependencies.
- Verify PostgreSQL connectivity.
- Extract the credit risk snapshot.
- Assess dataset completeness and identifier uniqueness.

### Phase 2 — Financial and Portfolio Analytics


```cmd
python python\05_portfolio_kpi_analysis.py
python python\06_sector_risk_analysis.py
python python\07_geographic_risk_analysis.py
python python\08_borrower_concentration_analysis.py
python python\09_financial_visualisations.py
```

Objectives:

- Calculate financial KPIs.
- Evaluate sector and geographical exposure.
- Analyse borrower concentration.
- Generate financial visualisations.

### Phase 3 — Stress Testing and Credit Monitoring


```cmd
python python\10_economic_stress_testing.py
python python\11_sql_python_reconciliation.py
python python\12_credit_risk_classification.py
python python\13_credit_monitoring_watchlist.py
```

Objectives:

- Evaluate baseline, adverse and severe scenarios.
- Reconcile SQL and Python calculations.
- Assess credit risk classifications.
- Generate credit monitoring outputs.

### Phase 4 — Predictive Model Data Preparation


```cmd
python python\14_model_data_assessment.py
python python\15_ml_dataset_extraction.py
python python\16_train_test_split.py
python python\17_feature_preprocessing.py
```

Objectives:

- Assess predictive modelling data.
- Extract the point-in-time prediction dataset.
- Separate training and testing borrowers.
- Standardise features using training-data statistics.

### Phase 5 — Predictive Modelling and Validation


```cmd
python python\18_logistic_regression_model.py
python python\19_model_performance_evaluation.py
python python\20_feature_predictive_analysis.py
```

Objectives:

- Train the exploratory NumPy logistic regression model.
- Evaluate held-out model performance.
- Compare performance against the majority-class baseline.
- Assess individual feature predictive relationships.

This sequence follows the established development workflow. A complete clean-environment execution test has not yet been performed.

## 9. Supporting Data Files

The data directory contains the following CSV datasets:

| File | Purpose |
|---|---|
| portfolio_snapshot.csv | Loan-level portfolio dataset |
| ml_prediction_dataset.csv | Eligible prediction dataset |
| ml_training_dataset.csv | Training observations |
| ml_testing_dataset.csv | Testing observations |
| ml_train_processed.csv | Preprocessed training observations |
| ml_test_processed.csv | Preprocessed testing observations |

These datasets represent synthetic financial records and previously generated analytical data.

## 10. Financial Analysis Outputs

The outputs directory includes:

- borrower_concentration_analysis.csv
- credit_monitoring_summary.csv
- credit_monitoring_watchlist.csv
- credit_risk_classification.csv
- geographic_risk_analysis.csv
- sector_risk_analysis.csv
- sql_python_reconciliation.csv
- stress_testing_detailed.csv
- stress_testing_summary.csv

## 11. Financial Visualisations

Five financial visualisations are retained:

- 01_sector_exposure.png
- 02_geographic_credit_loss.png
- 03_credit_risk_distribution.png
- 04_top_10_borrowers.png
- 05_economic_stress_testing.png

These visualisations provide supporting evidence for the portfolio analysis.

## 12. Predictive Model Outputs

The outputs directory also contains:

- feature_predictive_analysis.csv
- model_coefficients.csv
- model_data_assessment.csv
- model_performance_metrics.csv
- model_test_predictions.csv
- model_training_history.csv

### Saved Model Files

| File | Purpose |
|---|---|
| models/logistic_regression_model.json | Saved exploratory model parameters |
| models/preprocessing_parameters.json | Saved feature preprocessing parameters |

These files are retained for analytical transparency and experiment reproducibility.

The predictive model is not approved for deployment.

## 13. Power BI Integration

The public Power BI report is the public-preparation `.pbix` file in the `powerbi/` directory.

The report imports:

- data/portfolio_snapshot.csv
- outputs/model_performance_metrics.csv

To refresh the report:

1. Open the PBIX file using Power BI Desktop.
2. Select Home and Transform data.
3. Locate the ProjectFolder parameter.
4. Set the parameter to the local project root directory.
5. Select Close & Apply.
6. Refresh the report.
7. Compare the displayed results against the reference metrics.

The saved report can be viewed without reproducing the upstream PostgreSQL and Python workflow.

## 14. Reference Validation Results

| Metric | Expected Result |
|---|---:|
| Total Loans | 1,000 |
| Total Borrowers | 500 |
| Total Investment | $5,538,834,955.83 |
| Outstanding Exposure | $2,889,073,508.23 |
| Expected Credit Loss | $97,149,712.18 |
| Weighted PD | 6.67% |
| Capital Recovery Rate | 47.84% |
| Baseline ECL | $97.15M |
| Adverse ECL | $174.63M |
| Severe ECL | $339.24M |
| Eligible Model Records | 835 |
| Training Records | 664 |
| Testing Records | 171 |
| Model Accuracy | 93.57% |
| Baseline Accuracy | 93.57% |
| Model Recall | 0.00% |
| ROC-AUC | 0.490057 |

Financial results may be rounded in the dashboard.

## 15. Reproducibility Validation Status

| Validation Area | Status |
|---|---|
| PostgreSQL database objects | Verified in development environment |
| SQL schema export | Completed |
| Selected SQL definitions | Visually inspected |
| Python environment check | Passed |
| Core Python dependencies | Documented |
| Database connection credential sections | Reviewed |
| SQL and Python reconciliation | 10 of 10 checks passed |
| Power BI KPI reconciliation | 14 of 14 checks passed |
| Power BI alternative folder test | Passed locally |
| Independent database restoration | Not yet tested |
| Fresh Python environment installation | Not yet tested |
| Full independent workflow execution | Not yet tested |
| Cross-computer Power BI refresh | Not yet tested |

## 16. Security and Data Governance

- All project financial data is synthetic.
- Database passwords must never be committed to GitHub.
- Local virtual environments must be excluded from public repositories.
- Full project backup archives must be retained privately.
- Database backups must be reviewed before public distribution.
- Generated cache files and confidential configuration files must be excluded.
- The four identified database connection sections use interactive password entry.
- Repository-wide security review is required before publication.

## 17. Known Limitations

The project was developed and tested within a single local Windows environment.

A successful development environment test does not guarantee identical execution across all systems.

Database restoration, dependency installation, package compatibility and complete workflow execution require further independent testing.

The project uses synthetic data and simplified financial risk assumptions. It does not represent actual institutional investment performance or proprietary credit risk methodologies.

## 18. Conclusion

The project provides a structured and documented financial analytics workflow covering database management, data engineering, portfolio analytics, credit risk assessment, scenario modelling, exploratory predictive modelling and interactive business intelligence.

The retained scripts, SQL definitions, datasets, model parameters and analytical outputs provide a foundation for independent reproduction and further analytical development.

This project is intended exclusively for educational and professional portfolio demonstration purposes.
