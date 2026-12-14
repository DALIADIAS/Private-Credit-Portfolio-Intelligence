\# Private Credit \& Portfolio Risk Intelligence



\### Financial Analytics | Private Credit | Portfolio Risk | Economic Stress Testing | Predictive Modelling | Business Intelligence



\*\*Developed by Dalia Robin Dias | MSc Business Analytics | University College Dublin\*\*



\## Executive Summary



An end-to-end financial analytics solution designed to evaluate private credit portfolio performance, credit risk exposure, borrower financial health, portfolio concentration and economic stress scenarios.



The project integrates PostgreSQL, SQL, Python and Power BI to transform synthetic financial records into structured, decision-oriented portfolio intelligence.



The solution also incorporates exploratory predictive modelling, cross-platform financial reconciliation, data quality assessment and responsible model risk governance.



\## Portfolio at a Glance



| Portfolio Metric | Result |

|---|---:|

| Total Investment | $5.54 Billion |

| Outstanding Exposure | $2.89 Billion |

| Principal Recovered | $2.65 Billion |

| Interest Income | $1.05 Billion |

| Expected Credit Loss | $97.15 Million |

| Total Loans | 1,000 |

| Unique Borrowers | 500 |

| Economic Sectors | 8 |

| Countries | 10 |

| Geographical Regions | 3 |

| Weighted Probability of Default | 6.67% |

| Capital Recovery Rate | 47.84% |

| Expected Loss Ratio | 3.36% |

| Watchlist Loans | 558 |



\*\*Reporting Date:\*\* 31 December 2024



\*\*Currency:\*\* USD



\*\*Data Classification:\*\* Synthetic



\## Business Objectives



\- Monitor private credit investment exposure and capital recovery.

\- Evaluate borrower credit risk and expected financial losses.

\- Identify sector, geographical and borrower concentration risks.

\- Assess portfolio vulnerability under adverse economic conditions.

\- Establish a risk-based credit monitoring framework.

\- Investigate the predictive value of historical repayment behaviour.

\- Ensure analytical consistency across SQL, Python and Power BI.



\## Technology Stack



| Technology | Application |

|---|---|

| PostgreSQL | Relational database architecture |

| SQL | Financial calculations, analytical views and feature engineering |

| Python | Data processing, financial analytics and automation |

| Pandas | Data manipulation and validation |

| NumPy | Numerical analysis and logistic regression |

| Matplotlib | Financial data visualisation |

| Psycopg2 | PostgreSQL database integration |

| Power BI | Interactive business intelligence dashboards |

| Power Query | Data transformation and parameterised sources |

| DAX | Dynamic financial measures and risk calculations |

| GitHub | Source code distribution and technical documentation |



\## Project Architecture



PostgreSQL Database  

↓  

SQL Analytical Views  

↓  

Python Data Extraction and Quality Assessment  

↓  

Financial Analytics and Credit Risk Modelling  

↓  

Economic Stress Testing and Predictive Modelling  

↓  

Validated CSV Outputs  

↓  

Power Query and DAX  

↓  

Interactive Power BI Dashboards



\## Database Architecture



The relational database contains six tables and nine analytical SQL views.



\### Database Tables



\- borrowers

\- borrower\_financials

\- loans

\- repayments

\- credit\_risk\_assessments

\- economic\_indicators



\### Analytical SQL Views



\- vw\_borrower\_financial\_health

\- vw\_credit\_risk\_snapshot

\- vw\_executive\_kpis

\- vw\_geographic\_exposure

\- vw\_ml\_prediction\_dataset

\- vw\_portfolio\_snapshot

\- vw\_repayment\_performance

\- vw\_sector\_exposure

\- vw\_stress\_testing



\### SQL Capabilities Demonstrated



\- Relational database design.

\- Primary key and unique constraints.

\- Multi-table joins.

\- Common Table Expressions.

\- Conditional aggregation.

\- Financial ratio calculations.

\- Analytical view development.

\- Point-in-time feature engineering.

\- Economic scenario modelling.

\- Division-by-zero protection.

\- Cross-platform financial reconciliation.



[View SQL source files](sql/)

\## Power BI Dashboard Suite



The project contains six interactive analytical dashboard pages and an additional hidden KPI validation page.



\### 01 — Executive Overview



Provides a consolidated view of private credit investment exposure, expected credit losses, capital recovery and portfolio financial performance.



![Executive Overview](screenshots/01_executive_overview.png)



\### 02 — Credit Risk



Evaluates risk classifications, expected credit loss contributions, sector-level credit vulnerability and watchlist exposure.



![Credit Risk](screenshots/02_credit_risk.png)



\### 03 — Concentration



Assesses portfolio diversification across borrowers, sectors, countries and geographical regions using exposure concentration measures and the Herfindahl-Hirschman Index.



![Portfolio Concentration](screenshots/03_concentration.png)



\### 04 — Stress Testing



Evaluates expected credit losses under baseline, adverse and severe economic scenarios.



![Economic Stress Testing](screenshots/04_stress_testing.png)



\### 05 — Credit Monitoring



Supports risk-based monitoring and prioritisation of individual loans through a structured credit monitoring register.



![Credit Monitoring](screenshots/05_credit_monitoring.png)



\### 06 — Model Validation



Communicates exploratory predictive model performance, baseline comparisons, confusion matrix results and model governance conclusions.



![Predictive Model Validation](screenshots/06_model_validation.png)



[Download the Power BI report](powerbi/)



[Read the Power BI user guide](documentation/POWER_BI_GUIDE.md)





\### Credit Risk Exposure



High and Very High risk loans account for 53.8% of the simulated portfolio by loan count.



These loans represent approximately $1.57 billion in outstanding exposure and approximately 89.53% of total expected credit losses.



This highlights the importance of prioritised monitoring across higher-risk portfolio segments.



\### Portfolio Concentration



The ten largest borrowers represent 3.61% of total outstanding exposure.



The borrower-level Herfindahl-Hirschman Index is 22.35, indicating relatively dispersed borrower exposure within the simulated portfolio.



Geographical and sector concentration nevertheless remain important considerations.



\### Credit Monitoring



| Monitoring Priority | Loans |

|---|---:|

| Critical | 243 |

| Elevated | 295 |

| Review | 20 |

| Routine | 442 |

| Total | 1,000 |



The monitoring framework identifies 558 loans requiring watchlist attention.



\### Credit Risk Distribution



| Risk Category | Loans | Portfolio Share |

|---|---:|---:|

| Low | 312 | 31.2% |

| Medium | 150 | 15.0% |

| High | 295 | 29.5% |

| Very High | 243 | 24.3% |



\## Economic Stress Testing



The portfolio was evaluated under three illustrative economic scenarios.



| Scenario | PD Multiplier | LGD Adjustment | Expected Credit Loss | Loss Ratio |

|---|---:|---:|---:|---:|

| Baseline | 1.0x | 0 pp | $97.15M | 3.36% |

| Adverse | 1.5x | +10 pp | $174.63M | 6.04% |

| Severe | 2.5x | +20 pp | $339.24M | 11.74% |



Under the severe scenario, expected credit losses increase to approximately 3.49 times the baseline value.



This represents approximately $242.09 million in additional expected credit losses under the defined assumptions.



Outstanding exposure is held constant, while stressed PD and LGD are capped at 100%.



[Read the complete stress testing methodology](documentation/STRESS_TESTING.md)



\## Python Financial Visualisations



\### Sector Exposure



![Sector Exposure](outputs/01_sector_exposure.png)



\### Geographical Credit Loss



![Geographical Credit Loss](outputs/02_geographic_credit_loss.png)



\### Credit Risk Distribution



![Credit Risk Distribution](outputs/03_credit_risk_distribution.png)



\### Top 10 Borrower Concentration



![Top 10 Borrowers](outputs/04_top_10_borrowers.png)



\### Economic Stress Testing



![Economic Stress Testing](outputs/05_economic_stress_testing.png)



\## Predictive Modelling and Model Risk Governance



An exploratory NumPy-based logistic regression model was developed to investigate whether historical repayment behaviour could predict missed payments.



Approximately 36,000 synthetic historical repayment records were used in the dataset preparation process.



\### Model Development Framework



| Component | Result |

|---|---:|

| Eligible Loan Records | 835 |

| Unique Eligible Borrowers | 486 |

| Training Records | 664 |

| Testing Records | 171 |

| Engineered Features | 3 |

| Training and Testing Borrower Overlap | 0 |



Historical features were constructed using point-in-time repayment information, and training and testing observations were separated at borrower level.



Feature standardisation parameters were calculated using training data only.



\### Model Performance



| Evaluation Metric | Result |

|---|---:|

| Model Accuracy | 93.57% |

| Majority-Class Baseline Accuracy | 93.57% |

| ROC-AUC | 0.490057 |

| Recall | 0.00% |

| F1 Score | 0.000 |

| Balanced Accuracy | 50.00% |

| Brier Score | 0.062082 |



\### Confusion Matrix



| Actual / Predicted | Negative | Positive |

|---|---:|---:|

| Actual Negative | 160 | 0 |

| Actual Positive | 11 | 0 |



\### Model Governance Decision



\*\*NOT APPROVED FOR DEPLOYMENT\*\*



Despite achieving 93.57% accuracy, the model failed to outperform the majority-class baseline and identified none of the positive missed-payment cases.



The experiment demonstrates why accuracy alone is insufficient when evaluating imbalanced financial classification datasets.



The model was rejected for operational deployment. Its predictions are not used in the portfolio expected credit loss calculations.



[Read the full model validation report](documentation/MODEL_VALIDATION.md)



\## Financial Methodology



The analytical framework incorporates the following financial and credit risk calculations:



\- Expected Credit Loss = PD × LGD × Outstanding Exposure.

\- Exposure-Weighted Probability of Default.

\- Exposure-Weighted Interest Rate.

\- Expected Loss Ratio.

\- Capital Recovery Rate.

\- Borrower Concentration.

\- Herfindahl-Hirschman Index.

\- EBITDA Margin.

\- Net Profit Margin.

\- Debt-to-EBITDA Ratio.

\- Interest Coverage Ratio.

\- Debt-to-Equity Ratio.

\- Debt Service Coverage Proxy.

\- Net Debt.



[Read the complete credit risk methodology](documentation/RISK_METHODOLOGY.md)



\## Quality Assurance and Analytical Validation



| Validation Area | Result |

|---|---|

| Portfolio Data Quality Audit | Passed |

| Missing Portfolio Values | 0 |

| Duplicate Loan Identifiers | 0 |

| SQL and Python Reconciliation | 10/10 Passed |

| Power BI KPI Reconciliation | 14/14 Passed |

| Borrower-Level Dataset Separation | Passed |

| Power BI Navigation Testing | Completed |

| Local Data Source Portability | Passed |

| Python Environment Validation | Passed |

| Selected SQL Schema Definitions | Visually Verified |

| Identified Database Connection Sections | Reviewed |

| Predictive Model Deployment Assessment | Rejected |



The validation results demonstrate internal analytical consistency within the development environment.



Independent database restoration, fresh-environment installation and cross-computer compatibility remain untested.



[Read the complete quality assurance report](documentation/QUALITY_ASSURANCE.md)



\## Repository Structure



```text

Private-Credit-Portfolio-Intelligence/

│

├── data/

│   ├── Portfolio snapshot

│   └── Machine learning datasets

│

├── documentation/

│   ├── PROJECT\_OVERVIEW.md

│   ├── DATA\_DICTIONARY.md

│   ├── RISK\_METHODOLOGY.md

│   ├── STRESS\_TESTING.md

│   ├── MODEL\_VALIDATION.md

│   ├── POWER\_BI\_GUIDE.md

│   ├── REPRODUCIBILITY.md

│   └── QUALITY\_ASSURANCE.md

│

├── models/

│   ├── logistic\_regression\_model.json

│   └── preprocessing\_parameters.json

│

├── outputs/

│   ├── Financial analytics outputs

│   ├── Economic stress testing outputs

│   ├── Model evaluation outputs

│   └── Financial visualisations

│

├── powerbi/

│   └── Private Credit \& Portfolio Risk Intelligence.pbix

│

├── python/

│   └── 20 analytical Python scripts

│

├── sql/

│   ├── 01\_database\_schema.sql

│   └── ML\_Dataset\_Validation.sql

│

├── requirements.txt

└── README.md

```



\## Getting Started



\### View the Power BI Report



1\. Download and extract the repository.

2\. Install Microsoft Power BI Desktop on a compatible Windows computer.

3\. Open the PBIX file within the powerbi folder.

4\. Navigate between the six analytical dashboard pages.



The saved report contains previously imported data and can be inspected without refreshing its underlying data sources.



\### Refresh the Dashboard



1\. Open Power Query through Home and Transform data.

2\. Locate the ProjectFolder parameter.

3\. Update the parameter with the local project root directory.

4\. Select Close \& Apply.

5\. Refresh the report.



\### Configure Python



```cmd

python -m venv .venv

.venv\\Scripts\\activate

python -m pip install -r requirements.txt

python python\\01\_environment\_check.py

```



\### PostgreSQL Reproduction



The SQL schema export contains the database structure and analytical view definitions.



A compatible, data-containing database backup or equivalent synthetic source data is required to reproduce the complete upstream database workflow.



The exported schema alone does not populate the underlying database tables.



[Read the reproducibility guide](documentation/REPRODUCIBILITY.md)



\## Technical Documentation



| Document | Description |

|---|---|

| [Project Overview](documentation/PROJECT_OVERVIEW.md) | Business objectives and analytical scope |

| [Data Dictionary](documentation/DATA_DICTIONARY.md) | Dataset definitions and data governance |

| [Risk Methodology](documentation/RISK_METHODOLOGY.md) | Financial calculations and credit risk framework |

| [Stress Testing](documentation/STRESS_TESTING.md) | Economic scenario methodology |

| [Model Validation](documentation/MODEL_VALIDATION.md) | Predictive model evaluation and governance |

| [Power BI Guide](documentation/POWER_BI_GUIDE.md) | Dashboard navigation and refresh instructions |

| [Reproducibility](documentation/REPRODUCIBILITY.md) | Technical environment and execution workflow |

| [Quality Assurance](documentation/QUALITY_ASSURANCE.md) | Validation results and outstanding checks |



\## Skills Demonstrated



\### Financial Analytics



Private Credit Analytics · Portfolio Risk Analysis · Credit Risk Assessment · Expected Credit Loss · Borrower Financial Analysis · Economic Stress Testing · Concentration Risk · Credit Monitoring



\### Technical Analytics



SQL · PostgreSQL · Python · Pandas · NumPy · Data Engineering · Data Validation · Feature Engineering · Logistic Regression · Data Visualisation · Power BI · DAX · Power Query



\### Analytical Governance



Cross-Platform Reconciliation · Data Quality Assurance · Model Risk Governance · Data Leakage Prevention · Technical Documentation · Reproducibility · Analytical Decision Support



\## Future Enhancements



\- Independent database restoration and workflow reproduction.

\- Expanded borrower financial feature engineering.

\- Alternative predictive modelling approaches.

\- Out-of-time model validation.

\- Probability calibration assessment.

\- Macroeconomic scenario calibration.

\- Borrower correlation and portfolio contagion analysis.

\- Automated data quality testing.

\- More advanced dimensional data modelling.



\## Data Disclaimer



All borrower identities, financial records, repayment transactions and portfolio values used in this project are synthetic.



This is an independent professional portfolio project developed for educational and analytical demonstration purposes.



The project is not affiliated with any investment management institution and does not contain proprietary institutional financial information.



Expected credit losses, risk classifications and economic stress scenarios are simplified analytical representations rather than validated investment forecasts or regulatory calculations.



The predictive model is not approved for deployment.



The project must not be used for operational credit approval, live investment decisions, regulatory reporting or automated borrower classification.



\## Author



\*\*Dalia Robin Dias\*\*



MSc Business Analytics — UCD Michael Smurfit Graduate Business School, University College Dublin.



Areas of interest: Financial Analytics, Private Credit, Investment Analytics, Portfolio Risk Intelligence, Data Analytics and Business Intelligence.



\---



\*Transforming financial data into transparent, validated and decision-oriented portfolio intelligence.\*

