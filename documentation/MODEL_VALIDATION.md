# Predictive Model Validation — Private Credit & Portfolio Risk Intelligence

## 1. Executive Summary

This project implements an exploratory logistic regression model to investigate whether historical borrower repayment behaviour can predict future missed payments within a simulated private credit portfolio.

The model was evaluated against a majority-class baseline using multiple classification performance metrics.

Although the model achieved 93.57% accuracy, it demonstrated insufficient predictive capability and failed to identify positive missed-payment cases.

**Final Model Status: NOT APPROVED FOR DEPLOYMENT.**

## 2. Business Objective

The predictive modelling component investigates whether historical repayment behaviour can support:

- Early identification of borrower financial deterioration.
- Proactive credit monitoring.
- Prioritisation of borrower reviews.
- Identification of potential repayment difficulties.
- Development of future credit risk prediction capabilities.

The prediction target represents missed payments rather than confirmed borrower defaults.

## 3. Data Preparation

The analytical process uses approximately 36,000 synthetic historical repayment records covering 2022–2025.

Historical repayment information was reconstructed using a point-in-time approach to reduce temporal data leakage.

### Dataset Eligibility

| Attribute | Result |
|---|---:|
| Original Portfolio Loans | 1,000 |
| Eligible Model Loans | 835 |
| Excluded Loans | 165 |
| Unique Eligible Borrowers | 486 |
| Positive Target Cases | 77 |
| Negative Target Cases | 758 |
| Positive Target Rate | 9.22% |

Loans without complete required payment coverage during the target observation period were excluded.

## 4. Prediction Target

The model investigates missed-payment outcomes during January–March 2025.

| Target Value | Interpretation |
|---|---|
| 0 | No missed-payment event identified during the target period |
| 1 | At least one missed-payment event identified during the target period |

Historical features were constructed using information available before the prediction period.

The target should not be interpreted as a confirmed credit default or bankruptcy event.

## 5. Feature Engineering

Three historical repayment features were selected for the exploratory model.

| Feature | Description |
|---|---|
| historical_payments | Number of historical payment observations |
| historical_late_pct | Proportion of historical payments classified as late |
| historical_unpaid_pct | Proportion of historical payments classified as unpaid |

### Feature Correlation with Prediction Target

| Feature | Approximate Correlation |
|---|---:|
| historical_late_pct | 0.0605 |
| historical_payments | -0.0164 |
| historical_unpaid_pct | 0.0009 |

The observed correlations indicate very limited individual linear relationships with the prediction target.

## 6. Data Leakage Prevention

The following controls were implemented:

- Historical features were constructed before the target prediction period.
- Payments received after the historical cutoff were not treated as paid before that cutoff.
- Training and testing datasets were separated at borrower level.
- Borrower overlap between training and testing datasets was eliminated.
- Feature standardisation parameters were calculated using training data only.
- Future repayment outcomes were excluded from historical predictor variables.

These controls reduce identified sources of leakage but do not constitute independent model certification.

## 7. Training and Testing Strategy

| Dataset | Records | Positive Cases | Negative Cases |
|---|---:|---:|---:|
| Training | 664 | 66 | 598 |
| Testing | 171 | 11 | 160 |
| Total | 835 | 77 | 758 |

Approximately 80% of eligible loan records were allocated to training and 20% to testing.

The split was performed at borrower level to prevent the same borrower from appearing in both datasets.

**Borrower Overlap: 0**

## 8. Model Development

| Attribute | Description |
|---|---|
| Algorithm | Binary Logistic Regression |
| Implementation | Python and NumPy |
| Feature Count | 3 |
| Target Type | Binary Classification |
| Classification Threshold | 0.50 |
| Feature Standardisation | Training-data statistics |
| Evaluation Strategy | Borrower-separated holdout testing |
| Model Purpose | Exploratory Research |

The logistic regression model was implemented using NumPy because the local Windows environment restricted the execution of the intended scikit-learn components.

The implementation demonstrates the underlying mathematical approach to binary classification without relying on scikit-learn.

## 9. Baseline Model

A majority-class baseline was established to provide a minimum performance benchmark.

The baseline predicts the negative class for every testing observation.

Baseline Accuracy = Negative Testing Observations / Total Testing Observations

Baseline Accuracy = 160 / 171

**Baseline Accuracy: 93.57%**

## 10. Model Performance

| Evaluation Metric | Result |
|---|---:|
| Test Records | 171 |
| Accuracy | 93.57% |
| Baseline Accuracy | 93.57% |
| Precision | 0.00% |
| Recall | 0.00% |
| Specificity | 100.00% |
| F1 Score | 0.000 |
| Balanced Accuracy | 50.00% |
| ROC-AUC | 0.490057 |
| Brier Score | 0.062082 |
| Classification Threshold | 0.50 |

Precision is reported as zero under the evaluation convention used because the model generated no positive predictions.

## 11. Confusion Matrix

| Actual / Predicted | Predicted Negative | Predicted Positive |
|---|---:|---:|
| Actual Negative | 160 | 0 |
| Actual Positive | 11 | 0 |

| Classification Outcome | Count |
|---|---:|
| True Positives | 0 |
| True Negatives | 160 |
| False Positives | 0 |
| False Negatives | 11 |

The model classified every testing observation as negative at the selected classification threshold.

Consequently, all 11 positive missed-payment cases were incorrectly classified.

## 12. Performance Interpretation

### Accuracy

The model achieved 93.57% accuracy, identical to the majority-class baseline.

This demonstrates why accuracy alone is insufficient when evaluating imbalanced classification datasets.

### Recall

The model achieved zero recall, indicating that no actual positive cases were successfully identified.

### ROC-AUC

The ROC-AUC score of approximately 0.490 indicates that the model did not demonstrate meaningful ranking capability on the held-out testing dataset.

### Balanced Accuracy

Balanced accuracy of 50% reflects the model's inability to identify the positive class while correctly identifying the negative class.

### Brier Score

The Brier score measures the mean squared difference between predicted probabilities and observed binary outcomes.

The reported score of 0.062082 should be interpreted alongside class imbalance, discrimination performance and an appropriate probability-based benchmark.

A low Brier score alone does not establish reliable probability calibration.

## 13. Model Governance Decision

| Validation Criterion | Assessment |
|---|---|
| Data Leakage Controls | Implemented |
| Borrower Separation | Passed |
| Holdout Evaluation | Completed |
| Baseline Outperformance | Failed |
| Positive Case Identification | Failed |
| Predictive Discrimination | Inadequate |
| Operational Suitability | Not Established |
| Deployment Approval | Rejected |

The exploratory model must not be used to approve credit applications, estimate operational default probabilities, allocate capital or automatically classify borrowers.

The model outputs are not used in the portfolio's expected credit loss calculations.

## 14. Potential Model Improvements

Future research could investigate:

- Borrower financial statement information.
- Debt service coverage ratios.
- Leverage and liquidity indicators.
- Cash flow stability.
- Repayment behaviour trends.
- Collateral coverage ratios.
- Sector-specific financial conditions.
- Macroeconomic variables.
- Class imbalance treatment.
- Classification threshold optimisation.
- Alternative predictive algorithms.
- Cross-validation grouped by borrower.
- Independent out-of-time validation.
- Probability calibration assessment.

Any future model would require sufficient predictive evidence, representative data and appropriate governance approval before operational consideration.

## 15. Power BI Model Validation Dashboard

The Power BI Model Validation dashboard presents:

- Model accuracy.
- ROC-AUC.
- Recall.
- F1 score.
- Testing record count.
- Balanced accuracy.
- Model versus baseline accuracy comparison.
- Confusion matrix.
- Model governance decision.
- Documented performance limitations.

The dashboard communicates predictive performance transparently and avoids presenting high classification accuracy as evidence of model success.

## 16. Limitations

- All underlying portfolio and repayment records are synthetic.
- The prediction target represents missed payments rather than confirmed credit defaults.
- The available predictor variables provide limited predictive information.
- The dataset is substantially imbalanced.
- Only 11 positive observations are present in the testing dataset.
- Excluding loans with incomplete target-period coverage may introduce selection bias.
- External validation has not been performed.
- Model robustness across alternative economic periods has not been established.
- The model is not suitable for operational deployment.

## 17. Conclusion

The exploratory predictive modelling exercise demonstrates the complete analytical process of feature engineering, leakage prevention, borrower-level dataset separation, logistic regression implementation, baseline comparison and responsible model evaluation.

The experiment concludes that the selected historical repayment features do not provide sufficient evidence of reliable missed-payment prediction.

Rejecting an underperforming model is an essential component of responsible financial analytics and model risk governance.

**Final Decision: NOT APPROVED FOR DEPLOYMENT.**

This project is intended exclusively for educational and professional portfolio demonstration purposes.