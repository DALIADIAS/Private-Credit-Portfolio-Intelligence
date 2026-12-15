# Credit Risk Methodology — Private Credit & Portfolio Risk Intelligence

## 1. Methodology Overview
This project implements a simplified private credit risk assessment framework to evaluate financial exposure, expected credit losses, borrower concentration, capital recovery and credit monitoring priorities.

Financial calculations are implemented across PostgreSQL, Python and Power BI to support consistency, transparency and analytical reproducibility.

All calculations are based on a synthetic private credit portfolio as of 31 December 2024.

## 2. Core Credit Risk Parameters

### Probability of Default (PD)

Probability of Default represents the estimated likelihood of a borrower defaulting over an assumed risk assessment horizon.

The portfolio contains two PD fields:

- `base_pd`: Initial simulated probability of default.
- `pd`: Adjusted probability of default used in credit risk calculations.

PD values are represented as decimal fractions between 0 and 1.

### Loss Given Default (LGD)

Loss Given Default represents the estimated proportion of outstanding exposure that would be lost if a borrower defaults.

LGD reflects assumed recovery conditions and is represented as a decimal fraction.

### Exposure at Default (EAD)

For this simplified analytical framework, outstanding loan principal is used as a proxy for Exposure at Default.

EAD = Outstanding Exposure

This approach does not incorporate future drawdowns, credit conversion factors or discounted cash flow projections.

## 3. Expected Credit Loss

Expected Credit Loss estimates potential financial losses associated with borrower default.

**Formula:**

ECL = PD × LGD × EAD

Portfolio ECL = Sum of individual loan-level expected credit losses.

| Metric | Result |
|---|---:|
| Outstanding Exposure | $2,889,073,508.23 |
| Expected Credit Loss | $97,149,712.18 |
| Expected Loss Ratio | 3.36% |

### Expected Loss Ratio

Expected Loss Ratio = Total Expected Credit Loss / Total Outstanding Exposure × 100

This measure enables comparison of expected credit losses relative to portfolio exposure.

## 4. Exposure-Weighted Risk Metrics

### Weighted Probability of Default

Weighted PD = Sum of (Individual Loan PD × Outstanding Exposure) / Total Outstanding Exposure

**Portfolio Result: 6.67%**

Exposure weighting ensures that larger outstanding investments have a proportionately greater influence on portfolio risk assessment.

### Weighted Interest Rate

Weighted Interest Rate = Sum of (Loan Interest Rate × Outstanding Exposure) / Total Outstanding Exposure

**Portfolio Result: 10.40%**

This represents the exposure-weighted contractual interest rate rather than a realised investment return.

## 5. Capital Recovery Analysis

### Outstanding Exposure

Outstanding Exposure = Original Loan Principal − Principal Repaid

### Capital Recovery Rate

Capital Recovery Rate = Total Principal Repaid / Total Original Loan Principal × 100

| Financial Metric | Result |
|---|---:|
| Total Investment | $5,538,834,955.83 |
| Principal Recovered | $2,649,761,447.60 |
| Outstanding Exposure | $2,889,073,508.23 |
| Interest Income Received | $1,045,953,850.82 |
| Capital Recovery Rate | 47.84% |
| Remaining Principal Share | 52.16% |

Interest received is reported separately from principal recovery and does not represent net investment profit.

## 6. Credit Risk Classification

The simulated portfolio assigns individual loans to four credit risk categories.

| Risk Category | Loans | Portfolio Share | ECL Contribution |
|---|---:|---:|---:|
| Low | 312 | 31.20% | 3.98% |
| Medium | 150 | 15.00% | 6.49% |
| High | 295 | 29.50% | 25.06% |
| Very High | 243 | 24.30% | 64.47% |
| Total | 1,000 | 100.00% | 100.00% |

### High Risk Portfolio Exposure

High Risk Loans = Loans classified as High or Very High risk.

| Metric | Result |
|---|---:|
| High Risk Loans | 538 |
| High Risk Loan Share | 53.80% |
| High Risk Exposure | $1,572,117,442.15 |
| High Risk ECL Contribution | Approximately 89.53% |

The concentration of expected losses within higher-risk categories supports prioritised credit monitoring.

## 7. Portfolio Concentration Methodology

Portfolio concentration is assessed across borrowers, economic sectors, countries and geographical regions.

### Top 10 Borrower Concentration

Top 10 Borrower Share = Outstanding Exposure of the 10 Largest Borrowers / Total Outstanding Exposure × 100

**Portfolio Result: 3.61%**

Borrowers are ranked according to their aggregated outstanding exposure rather than individual loan amounts.

### Herfindahl-Hirschman Index (HHI)

Borrower HHI is calculated using the squared exposure share of each borrower.

HHI = Sum of Squared Borrower Exposure Shares × 10,000

Exposure shares are expressed as decimal fractions.

**Portfolio Result: 22.35**

Lower HHI values indicate greater borrower-level diversification. Higher values indicate greater exposure concentration.

The HHI is used as a descriptive portfolio concentration measure and does not represent a formal regulatory risk threshold.

### Geographical Concentration

Europe accounts for approximately 70.88% of outstanding portfolio exposure.

Despite relatively low borrower-level concentration, geographical concentration remains an important area for further monitoring.

## 8. Credit Monitoring Methodology

Monitoring priorities are assigned using a sequential rule-based classification.

| Monitoring Priority | Classification Rule | Loan Count |
|---|---|---:|
| Critical | Very High risk category | 243 |
| Elevated | High risk category | 295 |
| Review | Watchlist flag is True and neither of the previous conditions applies | 20 |
| Routine | All remaining loans | 442 |
| Total | Complete portfolio | 1,000 |

### Watchlist Ratio

Watchlist Ratio = Watchlist Loans / Total Loans × 100

**Portfolio Result: 55.80%**

### Monitoring Action Framework

- Critical: Immediate credit review and exposure assessment.
- Elevated: Enhanced monitoring and borrower assessment.
- Review: Investigation of early warning indicators.
- Routine: Standard periodic monitoring.

The loan-level monitoring register prioritises eligible loans according to expected credit loss in descending order.

## 9. Cross-Platform Validation

The project uses multiple analytical technologies to validate financial calculations.

| Technology | Purpose |
|---|---|
| PostgreSQL | Structured storage and SQL-based financial calculations |
| Python | Independent analytical calculations and data quality validation |
| Power BI | DAX-based measures and interactive portfolio reporting |
| Power Query | Data transformation and parameterised source configuration |

Core financial metrics were reconciled across SQL and Python, followed by validation of 14 core Power BI measures.

All 14 Power BI KPI values matched the established reference values at their displayed precision.

## 10. Methodological Limitations

- All borrower and financial records are synthetic.
- PD and LGD are simulated parameters rather than independently calibrated estimates.
- Outstanding exposure is used as a simplified proxy for EAD.
- Expected credit losses do not incorporate discounted future cash flows or multiple probability-weighted economic scenarios.
- Borrower correlations and portfolio contagion effects are not explicitly modelled.
- Credit monitoring classifications are illustrative rather than institutionally approved policies.
- The framework does not establish compliance with IFRS 9, Basel requirements or other regulatory standards.
- The exploratory predictive model is not used to determine the portfolio's simulated PD values.

## 11. Conclusion

The credit risk methodology provides a transparent and reproducible analytical framework for evaluating private credit exposure, potential financial losses, portfolio concentration and monitoring priorities.

The framework demonstrates financial analytics and risk assessment capabilities for educational and professional portfolio purposes. It is not intended for live investment decisions, regulatory reporting or operational credit approval.
