\# Reproducibility Guide — Private Credit \& Portfolio Risk Intelligence



\## 1. Purpose



This document describes the technical environment, database architecture, execution sequence, analytical dependencies and supporting files required to reproduce the Private Credit \& Portfolio Risk Intelligence project.



The project integrates PostgreSQL, SQL, Python and Power BI into a structured financial analytics workflow.



\## 2. Development Environment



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



\## 3. Project Directory Structure



```text

Private-Credit-Portfolio-Intelligence/

&#x20;   data/

&#x20;   documentation/

&#x20;   models/

&#x20;   outputs/

&#x20;   powerbi/

&#x20;   python/

&#x20;   sql/

&#x20;   requirements.txt

&#x20;   README.md

```



The local virtual environment and full project backup archive are excluded from public distribution.



\## 4. Python Environment Setup



Open Windows Command Prompt in the project root directory.



Create a new virtual environment:



```cmd

python -m venv .venv

```



Activate the environment:



```cmd

.venv\\Scripts\\activate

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

python python\\01\_environment\_check.py

```



Expected result:



```text

ENVIRONMENT VALIDATION PASSED

```



\## 5. PostgreSQL Database Architecture



Database name: private\_credit\_intelligence



Schema: public



\### Database Tables



| Table | Analytical Purpose |

|---|---|

| borrowers | Borrower information |

| borrower\_financials | Borrower financial statements and indicators |

| loans | Loan-level investment records |

| repayments | Historical repayment transactions |

| credit\_risk\_assessments | Credit risk assessment records |

| economic\_indicators | Economic indicator records |



\### Analytical SQL Views



| View | Purpose |

|---|---|

| vw\_borrower\_financial\_health | Borrower financial ratios |

| vw\_credit\_risk\_snapshot | Credit risk assessment |

| vw\_executive\_kpis | Executive financial metrics |

| vw\_geographic\_exposure | Geographical exposure analysis |

| vw\_ml\_prediction\_dataset | Predictive modelling dataset |

| vw\_portfolio\_snapshot | Consolidated portfolio data |

| vw\_repayment\_performance | Repayment performance analysis |

| vw\_sector\_exposure | Sector-level exposure analysis |

| vw\_stress\_testing | Economic stress scenario calculations |



\## 6. Database Schema Export



The readable PostgreSQL schema is located at:



`sql/01\_database\_schema.sql`



The schema was exported using pgAdmin with the following configuration:



\- Plain SQL format.

\- UTF-8 encoding.

\- Schema-only export.

\- Original ownership assignments excluded.

\- Original privileges excluded.

\- Tablespace assignments excluded.

\- Database creation and deletion options disabled.



The export contains database object definitions and analytical SQL logic.



The schema-only export does not contain the underlying table records.



\### Database Restoration



A separate PostgreSQL database backup was retained during development.



For full database reproduction, an authorised and reviewed data-containing backup or equivalent synthetic source data is required.



The backup restoration process should be performed against a new, empty database rather than the original development database.



The schema-only export can be executed using a compatible PostgreSQL psql client against an empty database. It includes PostgreSQL dump-specific commands.



Do not execute the schema export on a database already populated through a complete backup restoration.



Independent database restoration has not yet been verified.



\## 7. Database Connection Configuration



The development scripts use the following local connection settings:



| Parameter | Value |

|---|---|

| Host | localhost |

| Port | 5432 |

| Database | private\_credit\_intelligence |

| User | postgres |



Database passwords are requested interactively using Python's getpass function.



Users must provide their own PostgreSQL password.



The connection parameters may require adjustment for different local database configurations.



The postgres account is used for the local educational environment. A dedicated least-privilege database account would be preferable for production applications.



\## 8. Python Execution Sequence



Execute the following scripts from the project root directory after configuring the database and Python environment.



\### Phase 1 — Environment and Data Engineering



```cmd

python python\\01\_environment\_check.py

python python\\02\_database\_connection.py

python python\\03\_portfolio\_data\_extraction.py

python python\\04\_data\_quality\_audit.py

```



Objectives:



\- Validate Python dependencies.

\- Verify PostgreSQL connectivity.

\- Extract the credit risk snapshot.

\- Assess dataset completeness and identifier uniqueness.



\### Phase 2 — Financial and Portfolio Analytics



```cmd

python python\\05\_portfolio\_kpi\_analysis.py

python python\\06\_sector\_risk\_analysis.py

python python\\07\_geographic\_risk\_analysis.py

python python\\08\_borrower\_concentration\_analysis.py

python python\\09\_financial\_visualisations.py

```



Objectives:



\- Calculate financial KPIs.

\- Evaluate sector and geographical exposure.

\- Analyse borrower concentration.

\- Generate financial visualisations.



\### Phase 3 — Stress Testing and Credit Monitoring



```cmd

python python\\10\_economic\_stress\_testing.py

python python\\11\_sql\_python\_reconciliation.py

python python\\12\_credit\_risk\_classification.py

python python\\13\_credit\_monitoring\_watchlist.py

```



Objectives:



\- Evaluate baseline, adverse and severe scenarios.

\- Reconcile SQL and Python calculations.

\- Assess credit risk classifications.

\- Generate credit monitoring outputs.



\### Phase 4 — Predictive Model Data Preparation



```cmd

python python\\14\_model\_data\_assessment.py

python python\\15\_ml\_dataset\_extraction.py

python python\\16\_train\_test\_split.py

python python\\17\_feature\_preprocessing.py

```



Objectives:



\- Assess predictive modelling data.

\- Extract the point-in-time prediction dataset.

\- Separate training and testing borrowers.

\- Standardise features using training-data statistics.



\### Phase 5 — Predictive Modelling and Validation



```cmd

python python\\18\_logistic\_regression\_model.py

python python\\19\_model\_performance\_evaluation.py

python python\\20\_feature\_predictive\_analysis.py

```



Objectives:



\- Train the exploratory NumPy logistic regression model.

\- Evaluate held-out model performance.

\- Compare performance against the majority-class baseline.

\- Assess individual feature predictive relationships.



This sequence follows the established development workflow. A complete clean-environment execution test has not yet been performed.



\## 9. Supporting Data Files



The data directory contains the following CSV datasets:



| File | Purpose |

|---|---|

| portfolio\_snapshot.csv | Loan-level portfolio dataset |

| ml\_prediction\_dataset.csv | Eligible prediction dataset |

| ml\_training\_dataset.csv | Training observations |

| ml\_testing\_dataset.csv | Testing observations |

| ml\_train\_processed.csv | Preprocessed training observations |

| ml\_test\_processed.csv | Preprocessed testing observations |



These datasets represent synthetic financial records and previously generated analytical data.



\## 10. Financial Analysis Outputs



The outputs directory includes:



\- borrower\_concentration\_analysis.csv

\- credit\_monitoring\_summary.csv

\- credit\_monitoring\_watchlist.csv

\- credit\_risk\_classification.csv

\- geographic\_risk\_analysis.csv

\- sector\_risk\_analysis.csv

\- sql\_python\_reconciliation.csv

\- stress\_testing\_detailed.csv

\- stress\_testing\_summary.csv



\## 11. Financial Visualisations



Five financial visualisations are retained:



\- 01\_sector\_exposure.png

\- 02\_geographic\_credit\_loss.png

\- 03\_credit\_risk\_distribution.png

\- 04\_top\_10\_borrowers.png

\- 05\_economic\_stress\_testing.png



These visualisations provide supporting evidence for the portfolio analysis.



\## 12. Predictive Model Outputs



The outputs directory also contains:



\- feature\_predictive\_analysis.csv

\- model\_coefficients.csv

\- model\_data\_assessment.csv

\- model\_performance\_metrics.csv

\- model\_test\_predictions.csv

\- model\_training\_history.csv



\### Saved Model Files



| File | Purpose |

|---|---|

| models/logistic\_regression\_model.json | Saved exploratory model parameters |

| models/preprocessing\_parameters.json | Saved feature preprocessing parameters |



These files are retained for analytical transparency and experiment reproducibility.



The predictive model is not approved for deployment.



\## 13. Power BI Integration



The Power BI report is located at:



`powerbi/Private Credit \& Portfolio Risk Intelligence.pbix`



The report imports:



\- data/portfolio\_snapshot.csv

\- outputs/model\_performance\_metrics.csv



To refresh the report:



1\. Open the PBIX file using Power BI Desktop.

2\. Select Home and Transform data.

3\. Locate the ProjectFolder parameter.

4\. Set the parameter to the local project root directory.

5\. Select Close \& Apply.

6\. Refresh the report.

7\. Compare the displayed results against the reference metrics.



The saved report can be viewed without reproducing the upstream PostgreSQL and Python workflow.



\## 14. Reference Validation Results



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



\## 15. Reproducibility Validation Status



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



\## 16. Security and Data Governance



\- All project financial data is synthetic.

\- Database passwords must never be committed to GitHub.

\- Local virtual environments must be excluded from public repositories.

\- Full project backup archives must be retained privately.

\- Database backups must be reviewed before public distribution.

\- Generated cache files and confidential configuration files must be excluded.

\- The four identified database connection sections use interactive password entry.

\- Repository-wide security review is required before publication.



\## 17. Known Limitations



The project was developed and tested within a single local Windows environment.



A successful development environment test does not guarantee identical execution across all systems.



Database restoration, dependency installation, package compatibility and complete workflow execution require further independent testing.



The project uses synthetic data and simplified financial risk assumptions. It does not represent actual institutional investment performance or proprietary credit risk methodologies.



\## 18. Conclusion



The project provides a structured and documented financial analytics workflow covering database management, data engineering, portfolio analytics, credit risk assessment, scenario modelling, exploratory predictive modelling and interactive business intelligence.



The retained scripts, SQL definitions, datasets, model parameters and analytical outputs provide a foundation for independent reproduction and further analytical development.



This project is intended exclusively for educational and professional portfolio demonstration purposes.

