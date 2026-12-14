# Private Credit & Portfolio Risk Intelligence

**Author:** Dalia Robin Dias  
**Project Type:** Independent Financial Analytics Portfolio Project  
**Tools:** PostgreSQL, SQL, Python, NumPy, Pandas, Power BI, Power Query and DAX  
**Reporting Date:** 31 December 2024  
**Currency:** USD

## 1. Executive Summary

This project develops an end-to-end private credit portfolio analytics solution designed to support portfolio oversight, credit risk assessment, investment exposure monitoring and analytical decision-making.

The solution integrates database management, financial analytics, economic stress testing, exploratory predictive modelling and interactive business intelligence reporting.

## 2. Business Objectives

- Monitor outstanding portfolio exposure and capital recovery.
- Evaluate borrower-level credit risk and expected credit losses.
- Identify sector, geographical and borrower concentration risks.
- Assess portfolio vulnerability under simulated economic stress scenarios.
- Establish a risk-based credit monitoring framework.
- Evaluate the effectiveness and limitations of predictive models.

## 3. Portfolio Scope

| Metric | Portfolio Value |
|---|---:|
| Total Loans | 1,000 |
| Total Borrowers | 500 |
| Total Sectors | 8 |
| Total Countries | 10 |
| Total Regions | 3 |
| Total Investment | $5.54 billion |
| Outstanding Exposure | $2.89 billion |
| Expected Credit Loss | $97.15 million |
| Weighted Probability of Default | 6.67% |
| Capital Recovery Rate | 47.84% |
| Watchlist Loans | 558 |

## 4. Technical Architecture

The analytical workflow consists of five primary layers:

1. **Database Layer:** PostgreSQL for structured data storage and SQL-based financial analysis.
2. **Analytical Layer:** Python for data validation, risk calculations, portfolio analysis and scenario modelling.
3. **Predictive Modelling Layer:** NumPy-based logistic regression for exploratory missed-payment prediction.
4. **Business Intelligence Layer:** Power BI, Power Query and DAX for interactive financial reporting.
5. **Governance Layer:** Data quality checks, cross-platform reconciliation, model validation and technical documentation.

## 5. Business Intelligence Dashboards

The Power BI report contains six analytical dashboards:

- Executive Portfolio Overview
- Credit Risk Intelligence
- Portfolio Concentration
- Economic Stress Testing
- Credit Monitoring
- Predictive Model Validation

An additional hidden KPI validation page supports numerical reconciliation.

## 6. Key Analytical Findings

- High and Very High risk loans represent 53.8% of the simulated portfolio by loan count.
- Outstanding exposure associated with these loans totals approximately $1.57 billion.
- Europe represents 70.88% of outstanding portfolio exposure.
- The ten largest borrowers account for 3.61% of total outstanding exposure.
- Expected credit losses increase to approximately $339.24 million under the severe stress scenario.
- Approximately 55.8% of loans are identified for watchlist monitoring.

## 7. Predictive Model Governance

The exploratory logistic regression model achieved 93.57% test accuracy but failed to outperform the majority-class baseline.

The model demonstrated zero recall, zero F1 score and a ROC-AUC of approximately 0.490, indicating inadequate predictive performance.

**Model Status: Not Approved for Deployment.**

Further feature development, independent validation and representative real-world data would be required before operational consideration.

## 8. Intended Business Users

The solution is designed to demonstrate analytical capabilities relevant to:

- Private Credit Analysts
- Portfolio Risk Analysts
- Investment Analysts
- Credit Risk Managers
- Financial Data Analysts
- Portfolio Management Teams

## 9. Data and Methodology Disclaimer

All portfolio records, borrower information and financial transactions used in this project are synthetic.

The project is an independent educational and professional portfolio demonstration. It does not represent actual investment performance, proprietary institutional methodologies or confidential financial information.

Economic scenarios are illustrative assumptions rather than economic forecasts. Risk classifications and expected credit loss calculations are simplified analytical representations and are not intended for regulatory reporting or live investment decisions.

## 10. Project Outcome

The completed solution demonstrates an integrated approach to financial data analytics, credit risk intelligence, portfolio monitoring, scenario analysis, business intelligence and responsible predictive model evaluation.