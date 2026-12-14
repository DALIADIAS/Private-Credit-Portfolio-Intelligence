SELECT
    COUNT(*) AS total_records,

    COUNT(DISTINCT loan_id) AS unique_loans,

    COUNT(DISTINCT borrower_id) AS unique_borrowers,

    COUNT(*) FILTER (
        WHERE missed_payment_target = 1
    ) AS positive_targets,

    COUNT(*) FILTER (
        WHERE missed_payment_target = 0
    ) AS negative_targets,

    COUNT(*) - COUNT(DISTINCT loan_id)
        AS duplicate_loans,

    COUNT(*) FILTER (
        WHERE historical_on_time
            + historical_late
            + historical_unpaid
            <> historical_payments 
    ) AS inconsistent_history,

    COUNT(*) FILTER (
        WHERE historical_payments <= 0
    ) AS invalid_history

FROM vw_ml_prediction_dataset;