# Economic Stress Testing — Private Credit & Portfolio Risk Intelligence

## 1. Executive Summary

This economic stress testing framework evaluates the potential impact of deteriorating economic conditions on a simulated private credit portfolio.

The analysis measures changes in expected credit losses under three economic scenarios: Baseline, Adverse and Severe.

The framework supports portfolio vulnerability assessment, credit risk monitoring and illustrative capital planning.

## 2. Business Objectives

- Assess portfolio resilience under adverse economic conditions.
- Quantify potential increases in expected credit losses.
- Evaluate changes in portfolio loss ratios.
- Identify economic sectors vulnerable to stressed credit conditions.
- Support risk-based monitoring and illustrative capital planning.
- Demonstrate transparent and reproducible financial scenario analysis.

## 3. Portfolio Reference

| Metric | Baseline Value |
|---|---:|
| Reporting Date | 31 December 2024 |
| Total Loans | 1,000 |
| Total Borrowers | 500 |
| Economic Sectors | 8 |
| Outstanding Exposure | $2,889,073,508.23 |
| Expected Credit Loss | $97,149,712.18 |
| Weighted Probability of Default | 6.67% |
| Expected Loss Ratio | 3.36% |
| Currency | USD |

## 4. Economic Scenario Assumptions

Three illustrative economic scenarios are applied to the portfolio.

| Risk Parameter | Baseline | Adverse | Severe |
|---|---:|---:|---:|
| PD Multiplier | 1.0x | 1.5x | 2.5x |
| LGD Increase | 0 pp | 10 pp | 20 pp |
| Interest Rate Shock | 0 pp | 1.5 pp | 3 pp |
| Outstanding Exposure | Constant | Constant | Constant |

pp = percentage points.

Probability of Default and Loss Given Default are capped at 100%.

Interest rate shocks are considered separately for floating-rate interest burden analysis and are not directly included in the displayed ECL calculations.

### Baseline Scenario

Represents the existing simulated portfolio risk conditions without additional economic stress.

### Adverse Scenario

Represents deteriorating credit conditions through a 50% increase in probability of default and a 10 percentage-point increase in loss given default.

### Severe Scenario

Represents substantially deteriorating credit conditions through a 150% increase in probability of default and a 20 percentage-point increase in loss given default.

These scenarios are illustrative sensitivity assumptions rather than calibrated macroeconomic forecasts.

## 5. Calculation Methodology

### Stressed Probability of Default

Stressed PD = Minimum of (Original PD × Scenario Multiplier, 1)

### Stressed Loss Given Default

Stressed LGD = Minimum of (Original LGD + Scenario Adjustment, 1)

### Stressed Expected Credit Loss

Stressed ECL = Stressed PD × Stressed LGD × Outstanding Exposure

Portfolio-level expected credit loss is calculated by aggregating individual loan-level expected losses.

### Scenario Loss Ratio

Scenario Loss Ratio = Scenario Expected Credit Loss / Total Outstanding Exposure × 100

### Additional Expected Credit Loss

Additional ECL = Stressed ECL − Baseline ECL

### Expected Credit Loss Multiplier

ECL Multiplier = Stressed ECL / Baseline ECL

## 6. Stress Testing Results

| Scenario | Expected Credit Loss | Expected Loss Ratio | ECL Multiplier |
|---|---:|---:|---:|
| Baseline | $97.15M | 3.36% | 1.00x |
| Adverse | $174.63M | 6.04% | 1.80x |
| Severe | $339.24M | 11.74% | 3.49x |

### Incremental Expected Credit Loss

| Scenario | Additional Expected Loss |
|---|---:|
| Adverse | Approximately $77.48M |
| Severe | Approximately $242.09M |

### Change in Expected Loss Ratio

| Scenario | Increase Relative to Baseline |
|---|---:|
| Adverse | 2.68 percentage points |
| Severe | 8.38 percentage points |

All displayed financial results are rounded.

## 7. Sector-Level Stress Analysis

The framework evaluates economic stress across all eight portfolio sectors.

Sector-level analysis enables identification of areas with higher potential losses and relative credit vulnerability.

### Manufacturing Sector Case Study

| Scenario | Expected Credit Loss | Expected Loss Ratio |
|---|---:|---:|
| Baseline | $15.06M | 4.07% |
| Adverse | $26.94M | 7.28% |
| Severe | $52.13M | 14.10% |

The Manufacturing sector demonstrates a severe scenario loss ratio of 14.10%, compared with 11.74% across the complete portfolio.

This represents a difference of 2.36 percentage points and indicates greater relative vulnerability under the defined stress assumptions.

## 8. Power BI Implementation

The Economic Stress Testing dashboard includes:

- Baseline Expected Credit Loss.
- Adverse Expected Credit Loss.
- Severe Expected Credit Loss.
- Baseline Loss Ratio.
- Adverse Loss Ratio.
- Severe Loss Ratio.
- Economic scenario comparison chart.
- Sector-level stress analysis chart.
- Interactive sector filter.
- Documented scenario assumptions and analytical insights.

Scenario measures are calculated dynamically using DAX and respond to the selected portfolio sector.

The dashboard was tested using the Manufacturing sector to validate interactive calculation behaviour.

## 9. Cross-Platform Validation

The stress testing methodology was implemented using PostgreSQL, Python and Power BI.

Power BI scenario results were compared against previously established Python results.

| Validation Metric | Result |
|---|---|
| Baseline ECL | Passed |
| Adverse ECL | Passed |
| Severe ECL | Passed |
| Baseline Loss Ratio | Passed |
| Adverse Loss Ratio | Passed |
| Severe Loss Ratio | Passed |
| Sector Filter Interactivity | Passed |

All six headline scenario metrics matched the established reference values at their displayed precision.

## 10. Risk Management Considerations

The simulated findings support the following illustrative recommendations:

- Prioritise credit reviews for borrowers with elevated expected losses.
- Monitor sectors exhibiting higher stressed loss ratios.
- Assess potential capital buffer requirements under adverse conditions.
- Review collateral and recovery assumptions.
- Evaluate geographical and sector exposure concentrations.
- Perform periodic scenario sensitivity analysis.
- Consider additional liquidity, refinancing and borrower cash flow indicators.

These recommendations demonstrate analytical decision support rather than actionable institutional investment advice.

## 11. Methodological Limitations

- All financial records and borrower information are synthetic.
- Economic scenarios are illustrative rather than statistically calibrated forecasts.
- PD multipliers and LGD adjustments are predetermined assumptions.
- Outstanding exposure remains constant across scenarios.
- Borrower correlations and systemic contagion effects are not explicitly modelled.
- Dynamic loan repayments, refinancing and future drawdowns are not incorporated.
- Scenario probabilities are not assigned.
- Interest rate shocks are not directly incorporated into the displayed ECL measures.
- Discounted cash flow projections and regulatory capital calculations are outside the current scope.
- The framework does not establish compliance with IFRS 9, Basel requirements or regulatory stress testing standards.

## 12. Conclusion

The economic stress testing framework demonstrates how deteriorating credit conditions could materially increase expected losses within a simulated private credit portfolio.

Under the severe scenario, expected credit losses increase from approximately $97.15 million to $339.24 million, representing approximately 3.49 times the baseline expected loss.

The framework demonstrates financial scenario modelling, sensitivity analysis, credit risk assessment, cross-platform validation and interactive business intelligence reporting.

This project is intended exclusively for educational and professional portfolio demonstration purposes.