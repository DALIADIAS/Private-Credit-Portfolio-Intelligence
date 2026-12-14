# Power BI User Guide — Private Credit & Portfolio Risk Intelligence

## 1. Overview

The Private Credit & Portfolio Risk Intelligence dashboard provides an interactive business intelligence solution for monitoring simulated private credit investments, financial exposure, expected credit losses, portfolio concentration, economic stress scenarios and predictive model performance.

The report was developed using Microsoft Power BI Desktop, Power Query and DAX.

## 2. System Requirements

- Windows operating system.
- Microsoft Power BI Desktop.
- Access to the project repository.
- Access to the supporting CSV datasets for data refresh.
- Sufficient local storage for the project files.

A PostgreSQL database connection or Python installation is not required to view the saved Power BI report.

PostgreSQL and Python are required only when reproducing the upstream analytical workflow.

## 3. Report Location

The Power BI report is located at:

`powerbi/Private Credit & Portfolio Risk Intelligence.pbix`

### Required Data Sources

| File | Purpose |
|---|---|
| data/portfolio_snapshot.csv | Portfolio financial and credit risk data |
| outputs/model_performance_metrics.csv | Predictive model evaluation results |

The report uses imported data rather than a live database connection.

## 4. Opening the Report

1. Download the project repository.
2. Extract the downloaded ZIP archive if applicable.
3. Open the powerbi folder.
4. Open Private Credit & Portfolio Risk Intelligence.pbix using Power BI Desktop.
5. Allow the report to load.
6. Navigate between the analytical dashboard pages.

The saved report contains previously imported data. Users can inspect the existing dashboard without refreshing its data sources.

## 5. Dashboard Structure

### Page 1 — Executive Overview

Provides a consolidated view of portfolio financial performance and risk exposure.

Key metrics:

- Total investment.
- Outstanding exposure.
- Expected credit loss.
- Total loans.
- Weighted probability of default.
- Capital recovery rate.

Business purpose: Executive portfolio oversight and financial performance monitoring.

### Page 2 — Credit Risk

Provides detailed analysis of portfolio credit risk classifications and expected losses.

Analytical areas:

- Credit risk distribution.
- High-risk loan exposure.
- Expected credit loss contribution.
- Watchlist monitoring.
- Sector-level credit risk.

Business purpose: Identification of elevated credit risk and potential financial vulnerability.

### Page 3 — Concentration

Evaluates portfolio diversification and exposure concentration.

Analytical areas:

- Borrower concentration.
- Sector concentration.
- Country exposure.
- Regional exposure.
- Top 10 borrower concentration.
- Herfindahl-Hirschman Index.

Business purpose: Identification of concentration risks across borrowers and portfolio segments.

### Page 4 — Stress Testing

Evaluates potential changes in expected credit losses under illustrative economic scenarios.

Scenario classifications:

- Baseline.
- Adverse.
- Severe.

Analytical areas:

- Scenario expected credit losses.
- Scenario loss ratios.
- Sector-level stress analysis.
- Comparative economic sensitivity.

Business purpose: Portfolio vulnerability assessment and illustrative financial risk planning.

### Page 5 — Credit Monitoring

Supports prioritised monitoring of individual loans using rule-based risk classifications.

Monitoring categories:

- Critical.
- Elevated.
- Review.
- Routine.

The monitoring register focuses on loans requiring additional attention and excludes routine monitoring cases.

Business purpose: Identification and prioritisation of credit review activities.

### Page 6 — Model Validation

Communicates the performance and limitations of the exploratory missed-payment prediction model.

Evaluation metrics:

- Accuracy.
- ROC-AUC.
- Recall.
- F1 score.
- Testing record count.
- Balanced accuracy.
- Confusion matrix.
- Majority-class baseline comparison.

Business purpose: Transparent predictive model evaluation and responsible model governance.

Model Status: NOT APPROVED FOR DEPLOYMENT.

### Hidden Page — KPI Validation

An additional hidden report page supports internal financial KPI reconciliation.

This page is excluded from the standard dashboard navigation.

## 6. Dashboard Navigation

A consistent navigation bar is available across all six analytical pages.

In Power BI Desktop editing mode, hold Ctrl and click the desired navigation button.

Users can navigate directly between:

- Executive Overview
- Credit Risk
- Concentration
- Stress Testing
- Credit Monitoring
- Model Validation

Interactive slicers enable analysis of applicable portfolio segments.

Clear slicer selections to return to the unfiltered portfolio view.

Written analytical commentary may describe the complete portfolio and should not be assumed to update dynamically when slicers are applied.

## 7. Data Model Architecture

The Power BI data model contains four tables.

| Table | Purpose |
|---|---|
| Fact_Portfolio | Main loan-level financial and credit risk dataset |
| Model_Performance | Predictive model evaluation metrics |
| Actual_Class | Actual outcome labels for the confusion matrix |
| Predicted_Class | Predicted outcome labels for the confusion matrix |

The tables are intentionally disconnected.

Fact_Portfolio contains the main portfolio analytical dataset, while the supporting model evaluation tables operate independently.

The confusion matrix is implemented using DAX measures and disconnected classification tables.

The report does not implement a conventional star schema because the current scope uses a consolidated loan-level portfolio snapshot and separate model evaluation outputs.

## 8. Power Query Implementation

Power Query supports:

- CSV data import.
- Header promotion.
- Data type configuration.
- Financial column formatting requirements.
- Parameterised file paths.
- Data source portability.

Financial columns use fixed decimal data types where appropriate.

Risk probability fields are maintained as decimal values and displayed as percentages in relevant report measures.

## 9. DAX Implementation

DAX measures support the following analytical calculations:

- Total investment.
- Outstanding exposure.
- Principal recovered.
- Interest income.
- Expected credit loss.
- Weighted probability of default.
- Weighted interest rate.
- Capital recovery rate.
- Expected loss ratio.
- High-risk exposure.
- Watchlist monitoring.
- Borrower concentration.
- Herfindahl-Hirschman Index.
- Economic stress testing.
- Model evaluation metrics.
- Confusion matrix calculations.

Measures respond to applicable report filter contexts.

The predictive model metrics remain separate from portfolio credit risk calculations.

## 10. Data Source Configuration

The report uses a Power Query parameter named:

`ProjectFolder`

This parameter defines the root directory of the project.

### Parameter Configuration

| Attribute | Configuration |
|---|---|
| Name | ProjectFolder |
| Type | Text |
| Required | Yes |
| Suggested Values | Any value |

Example local project folder:

`C:\Projects\Private-Credit-Portfolio-Intelligence`

The actual parameter value must match the directory where the user has extracted the project.

Do not include the data or outputs subfolder in the parameter value.

### Parameterised Portfolio Source

```powerquery
Source = Csv.Document(
    File.Contents(ProjectFolder & "\data\portfolio_snapshot.csv"),
    [Delimiter=",", Columns=27, Encoding=65001, QuoteStyle=QuoteStyle.None]
)
```

### Parameterised Model Performance Source

```powerquery
Source = Csv.Document(
    File.Contents(ProjectFolder & "\outputs\model_performance_metrics.csv"),
    [Delimiter=",", Columns=2, Encoding=65001, QuoteStyle=QuoteStyle.None]
)
```

These source expressions allow the report to locate its supporting CSV files relative to the project root directory.

## 11. Refreshing the Report

To configure data refresh on a different local installation:

1. Download and extract the complete project repository.
2. Preserve the existing folder structure.
3. Open the Power BI report.
4. Select Home.
5. Select Transform data.
6. Locate the ProjectFolder parameter.
7. Update its Current Value with the local project root directory.
8. Select Close & Apply.
9. Select Refresh.
10. Confirm that the refresh completes without errors.
11. Verify the headline portfolio and model performance metrics.
12. Save the report.

## 12. Reference KPI Validation

The following values represent the original synthetic portfolio snapshot.

| Metric | Expected Result |
|---|---:|
| Total Loans | 1,000 |
| Total Borrowers | 500 |
| Total Investment | $5,538,834,955.83 |
| Outstanding Exposure | $2,889,073,508.23 |
| Principal Recovered | $2,649,761,447.60 |
| Interest Income | $1,045,953,850.82 |
| Expected Credit Loss | $97,149,712.18 |
| Weighted PD | 6.67% |
| Weighted Interest Rate | 10.40% |
| Expected Loss Ratio | 3.36% |
| Capital Recovery Rate | 47.84% |
| Watchlist Loans | 558 |
| High and Very High Risk Loans | 538 |
| High Risk Exposure | $1,572,117,442.15 |

Clear all applicable report filters before comparing results with the reference values.

Displayed dashboard values may be rounded for readability.

## 13. Model Performance Validation

| Metric | Expected Result |
|---|---:|
| Model Accuracy | 93.57% |
| Baseline Accuracy | 93.57% |
| ROC-AUC | 0.490057 |
| Recall | 0.00% |
| F1 Score | 0.000 |
| Testing Records | 171 |
| Balanced Accuracy | 50.00% |
| True Positives | 0 |
| True Negatives | 160 |
| False Positives | 0 |
| False Negatives | 11 |

The model validation results relate to the saved exploratory model experiment.

Refreshing the Power BI report does not automatically retrain the predictive model.

## 14. Data Source Portability Testing

The report underwent a local data source portability test.

The testing procedure involved:

1. Creating an alternative project directory.
2. Copying both required CSV datasets.
3. Updating the ProjectFolder parameter.
4. Refreshing the report.
5. Verifying portfolio financial metrics.
6. Verifying predictive model performance metrics.
7. Restoring the original project directory.
8. Refreshing and saving the report.

The alternative directory test confirmed that both data sources could be configured using a single folder parameter in the original development environment.

Independent cross-computer compatibility testing has not been performed.

## 15. Troubleshooting

| Issue | Recommended Action |
|---|---|
| File not found | Verify the ProjectFolder parameter. |
| CSV source error | Confirm that both required CSV files exist in their respective folders. |
| Incorrect KPI values | Clear report filters and compare against reference values. |
| Navigation button not responding | Hold Ctrl while clicking in Power BI Desktop editing mode. |
| Refresh unsuccessful | Inspect Power Query for source or transformation errors. |
| Incorrect model metrics | Verify the model_performance_metrics.csv file. |
| Report does not open | Confirm that Power BI Desktop is installed and compatible with the report. |
| Unexpected data types | Review Power Query column type transformations. |

## 16. Data Refresh Limitations

- The report uses imported CSV datasets.
- The report is not connected to a live institutional credit platform.
- Refreshing Power BI does not execute the upstream PostgreSQL or Python scripts.
- Predictive model retraining requires execution of the separate modelling workflow.
- Source schema changes may require Power Query and DAX modifications.
- Written analytical commentary may require manual updates when source data changes.
- The current project has not been deployed to Power BI Service.
- Scheduled refresh and enterprise access controls are outside the current project scope.

## 17. Data Privacy and Disclaimer

All underlying financial records and borrower information are synthetic.

The report does not contain actual institutional investment data, confidential client information or proprietary credit assessment methodologies.

The dashboard is intended for educational and professional portfolio demonstration purposes.

It must not be used for operational credit approval, investment decisions, regulatory reporting or automated borrower classification.

## 18. Conclusion

The Power BI solution demonstrates interactive financial reporting, credit risk analytics, portfolio concentration analysis, economic stress testing, credit monitoring, predictive model governance and parameterised data source configuration.

The report integrates previously generated SQL and Python analytical outputs into an accessible business intelligence environment.