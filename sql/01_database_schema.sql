--
-- PostgreSQL database dump
--

\restrict syHfsebIs75lydbMCmMgoPijCBOR07BmMU8bg3g5O33V3JZtNF4OeD2jghBPaaX

-- Dumped from database version 18.7
-- Dumped by pg_dump version 18.7

-- Started on 2026-12-13 13:19:55

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_table_access_method = heap;

--
-- TOC entry 228 (class 1259 OID 16484)
-- Name: borrower_financials; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.borrower_financials (
    financial_id integer NOT NULL,
    borrower_id integer NOT NULL,
    reporting_date date NOT NULL,
    revenue numeric(18,2) NOT NULL,
    ebitda numeric(18,2) NOT NULL,
    net_income numeric(18,2),
    total_assets numeric(18,2),
    total_liabilities numeric(18,2),
    total_debt numeric(18,2),
    cash_and_equivalents numeric(18,2),
    interest_expense numeric(18,2),
    annual_debt_service numeric(18,2),
    operating_cash_flow numeric(18,2),
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT borrower_financials_annual_debt_service_check CHECK ((annual_debt_service >= (0)::numeric)),
    CONSTRAINT borrower_financials_cash_and_equivalents_check CHECK ((cash_and_equivalents >= (0)::numeric)),
    CONSTRAINT borrower_financials_interest_expense_check CHECK ((interest_expense >= (0)::numeric)),
    CONSTRAINT borrower_financials_revenue_check CHECK ((revenue >= (0)::numeric)),
    CONSTRAINT borrower_financials_total_assets_check CHECK ((total_assets >= (0)::numeric)),
    CONSTRAINT borrower_financials_total_debt_check CHECK ((total_debt >= (0)::numeric)),
    CONSTRAINT borrower_financials_total_liabilities_check CHECK ((total_liabilities >= (0)::numeric))
);


--
-- TOC entry 227 (class 1259 OID 16483)
-- Name: borrower_financials_financial_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.borrower_financials ALTER COLUMN financial_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.borrower_financials_financial_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 220 (class 1259 OID 16391)
-- Name: borrowers; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.borrowers (
    borrower_id integer NOT NULL,
    company_name character varying(150) NOT NULL,
    sector character varying(100) NOT NULL,
    industry character varying(100),
    country character varying(100) NOT NULL,
    region character varying(100),
    company_size character varying(50),
    established_year integer,
    credit_rating character varying(10),
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


--
-- TOC entry 219 (class 1259 OID 16390)
-- Name: borrowers_borrower_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.borrowers ALTER COLUMN borrower_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.borrowers_borrower_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 226 (class 1259 OID 16458)
-- Name: credit_risk_assessments; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.credit_risk_assessments (
    assessment_id integer NOT NULL,
    loan_id integer NOT NULL,
    assessment_date date NOT NULL,
    credit_rating character varying(10) NOT NULL,
    probability_of_default numeric(7,6) NOT NULL,
    loss_given_default numeric(7,6) NOT NULL,
    exposure_at_default numeric(18,2) NOT NULL,
    risk_category character varying(20) NOT NULL,
    watchlist_flag boolean DEFAULT false,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT credit_risk_assessments_exposure_at_default_check CHECK ((exposure_at_default >= (0)::numeric)),
    CONSTRAINT credit_risk_assessments_loss_given_default_check CHECK (((loss_given_default >= (0)::numeric) AND (loss_given_default <= (1)::numeric))),
    CONSTRAINT credit_risk_assessments_probability_of_default_check CHECK (((probability_of_default >= (0)::numeric) AND (probability_of_default <= (1)::numeric)))
);


--
-- TOC entry 225 (class 1259 OID 16457)
-- Name: credit_risk_assessments_assessment_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.credit_risk_assessments ALTER COLUMN assessment_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.credit_risk_assessments_assessment_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 230 (class 1259 OID 16510)
-- Name: economic_indicators; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.economic_indicators (
    indicator_id integer NOT NULL,
    reporting_date date NOT NULL,
    country character varying(100) NOT NULL,
    gdp_growth_rate numeric(8,4),
    inflation_rate numeric(8,4),
    policy_interest_rate numeric(8,4),
    unemployment_rate numeric(8,4),
    corporate_credit_spread_bps numeric(10,2),
    data_source character varying(150) NOT NULL,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


--
-- TOC entry 229 (class 1259 OID 16509)
-- Name: economic_indicators_indicator_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.economic_indicators ALTER COLUMN indicator_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.economic_indicators_indicator_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 222 (class 1259 OID 16406)
-- Name: loans; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.loans (
    loan_id integer NOT NULL,
    borrower_id integer NOT NULL,
    loan_type character varying(50) NOT NULL,
    origination_date date NOT NULL,
    maturity_date date NOT NULL,
    loan_amount numeric(18,2) NOT NULL,
    outstanding_balance numeric(18,2) NOT NULL,
    interest_rate numeric(6,4) NOT NULL,
    interest_type character varying(20),
    currency character(3) DEFAULT 'USD'::bpchar,
    collateral_value numeric(18,2),
    seniority character varying(50),
    loan_status character varying(30) NOT NULL,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT loans_check CHECK ((maturity_date > origination_date)),
    CONSTRAINT loans_collateral_value_check CHECK ((collateral_value >= (0)::numeric)),
    CONSTRAINT loans_interest_rate_check CHECK ((interest_rate >= (0)::numeric)),
    CONSTRAINT loans_loan_amount_check CHECK ((loan_amount > (0)::numeric)),
    CONSTRAINT loans_outstanding_balance_check CHECK ((outstanding_balance >= (0)::numeric))
);


--
-- TOC entry 221 (class 1259 OID 16405)
-- Name: loans_loan_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.loans ALTER COLUMN loan_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.loans_loan_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 224 (class 1259 OID 16434)
-- Name: repayments; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.repayments (
    repayment_id integer NOT NULL,
    loan_id integer NOT NULL,
    scheduled_payment_date date NOT NULL,
    actual_payment_date date,
    scheduled_amount numeric(18,2) NOT NULL,
    principal_paid numeric(18,2) DEFAULT 0 NOT NULL,
    interest_paid numeric(18,2) DEFAULT 0 NOT NULL,
    payment_status character varying(30) NOT NULL,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT repayments_interest_paid_check CHECK ((interest_paid >= (0)::numeric)),
    CONSTRAINT repayments_principal_paid_check CHECK ((principal_paid >= (0)::numeric)),
    CONSTRAINT repayments_scheduled_amount_check CHECK ((scheduled_amount > (0)::numeric))
);


--
-- TOC entry 223 (class 1259 OID 16433)
-- Name: repayments_repayment_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.repayments ALTER COLUMN repayment_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.repayments_repayment_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 233 (class 1259 OID 16532)
-- Name: vw_borrower_financial_health; Type: VIEW; Schema: public; Owner: -
--

CREATE VIEW public.vw_borrower_financial_health AS
 SELECT f.financial_id,
    f.borrower_id,
    b.company_name,
    b.sector,
    b.country,
    b.region,
    b.credit_rating,
    f.reporting_date,
    f.revenue,
    f.ebitda,
    f.net_income,
    f.total_assets,
    f.total_liabilities,
    f.total_debt,
    f.cash_and_equivalents,
    f.interest_expense,
    f.annual_debt_service,
    f.operating_cash_flow,
    round(((f.ebitda * (100)::numeric) / NULLIF(f.revenue, (0)::numeric)), 2) AS ebitda_margin_pct,
    round(((f.net_income * (100)::numeric) / NULLIF(f.revenue, (0)::numeric)), 2) AS net_profit_margin_pct,
    round((f.total_debt / NULLIF(f.ebitda, (0)::numeric)), 2) AS debt_to_ebitda,
    round((f.ebitda / NULLIF(f.interest_expense, (0)::numeric)), 2) AS ebitda_interest_coverage,
    round((f.operating_cash_flow / NULLIF(f.annual_debt_service, (0)::numeric)), 2) AS dscr_proxy,
    (f.total_assets - f.total_liabilities) AS total_equity,
    round((f.total_debt / NULLIF((f.total_assets - f.total_liabilities), (0)::numeric)), 2) AS debt_to_equity,
    (f.total_debt - f.cash_and_equivalents) AS net_debt
   FROM (public.borrower_financials f
     JOIN public.borrowers b ON ((f.borrower_id = b.borrower_id)));


--
-- TOC entry 231 (class 1259 OID 16522)
-- Name: vw_portfolio_snapshot; Type: VIEW; Schema: public; Owner: -
--

CREATE VIEW public.vw_portfolio_snapshot AS
 SELECT l.loan_id,
    l.borrower_id,
    b.company_name,
    b.sector,
    b.industry,
    b.country,
    b.region,
    b.credit_rating,
    l.loan_type,
    l.interest_type,
    l.interest_rate,
    l.origination_date,
    l.maturity_date,
    l.currency,
    l.loan_amount,
    l.collateral_value,
    '2024-12-31'::date AS reporting_date,
    COALESCE(p.principal_repaid, (0)::numeric) AS principal_repaid,
    COALESCE(p.interest_received, (0)::numeric) AS interest_received,
    (l.loan_amount - COALESCE(p.principal_repaid, (0)::numeric)) AS outstanding_exposure
   FROM ((public.loans l
     JOIN public.borrowers b ON ((l.borrower_id = b.borrower_id)))
     LEFT JOIN ( SELECT repayments.loan_id,
            sum(repayments.principal_paid) AS principal_repaid,
            sum(repayments.interest_paid) AS interest_received
           FROM public.repayments
          WHERE (repayments.actual_payment_date <= '2024-12-31'::date)
          GROUP BY repayments.loan_id) p ON ((l.loan_id = p.loan_id)))
  WHERE (l.origination_date <= '2024-12-31'::date);


--
-- TOC entry 232 (class 1259 OID 16527)
-- Name: vw_credit_risk_snapshot; Type: VIEW; Schema: public; Owner: -
--

CREATE VIEW public.vw_credit_risk_snapshot AS
 WITH risk_inputs AS (
         SELECT p.loan_id,
            p.borrower_id,
            p.company_name,
            p.sector,
            p.industry,
            p.country,
            p.region,
            p.credit_rating,
            p.loan_type,
            p.interest_type,
            p.interest_rate,
            p.origination_date,
            p.maturity_date,
            p.currency,
            p.loan_amount,
            p.collateral_value,
            p.reporting_date,
            p.principal_repaid,
            p.interest_received,
            p.outstanding_exposure,
                CASE p.credit_rating
                    WHEN 'AAA'::text THEN 0.001
                    WHEN 'AA'::text THEN 0.003
                    WHEN 'A'::text THEN 0.008
                    WHEN 'BBB'::text THEN 0.015
                    WHEN 'BB'::text THEN 0.040
                    WHEN 'B'::text THEN 0.080
                    ELSE 0.180
                END AS base_pd,
                CASE
                    WHEN ((p.credit_rating)::text = ANY ((ARRAY['AAA'::character varying, 'AA'::character varying, 'A'::character varying])::text[])) THEN 0.25
                    WHEN ((p.credit_rating)::text = ANY ((ARRAY['BBB'::character varying, 'BB'::character varying])::text[])) THEN 0.40
                    ELSE 0.55
                END AS lgd,
            r.overdue_payments
           FROM (public.vw_portfolio_snapshot p
             CROSS JOIN LATERAL ( SELECT count(*) AS overdue_payments
                   FROM public.repayments r_1
                  WHERE ((r_1.loan_id = p.loan_id) AND (r_1.scheduled_payment_date < p.reporting_date) AND ((r_1.actual_payment_date IS NULL) OR (r_1.actual_payment_date > p.reporting_date)))) r)
        ), risk_calculation AS (
         SELECT risk_inputs.loan_id,
            risk_inputs.borrower_id,
            risk_inputs.company_name,
            risk_inputs.sector,
            risk_inputs.industry,
            risk_inputs.country,
            risk_inputs.region,
            risk_inputs.credit_rating,
            risk_inputs.loan_type,
            risk_inputs.interest_type,
            risk_inputs.interest_rate,
            risk_inputs.origination_date,
            risk_inputs.maturity_date,
            risk_inputs.currency,
            risk_inputs.loan_amount,
            risk_inputs.collateral_value,
            risk_inputs.reporting_date,
            risk_inputs.principal_repaid,
            risk_inputs.interest_received,
            risk_inputs.outstanding_exposure,
            risk_inputs.base_pd,
            risk_inputs.lgd,
            risk_inputs.overdue_payments,
            LEAST(0.95, (risk_inputs.base_pd * ((1)::numeric + ((risk_inputs.overdue_payments)::numeric * 0.25)))) AS pd
           FROM risk_inputs
        )
 SELECT loan_id,
    borrower_id,
    company_name,
    sector,
    industry,
    country,
    region,
    credit_rating,
    loan_type,
    interest_type,
    interest_rate,
    origination_date,
    maturity_date,
    currency,
    loan_amount,
    collateral_value,
    reporting_date,
    principal_repaid,
    interest_received,
    outstanding_exposure,
    base_pd,
    lgd,
    overdue_payments,
    pd,
    round(((pd * lgd) * outstanding_exposure), 2) AS expected_credit_loss,
        CASE
            WHEN (pd >= 0.10) THEN 'Very High'::text
            WHEN (pd >= 0.05) THEN 'High'::text
            WHEN (pd >= 0.02) THEN 'Medium'::text
            ELSE 'Low'::text
        END AS risk_category,
    ((pd >= 0.05) OR (overdue_payments >= 3)) AS watchlist_flag
   FROM risk_calculation;


--
-- TOC entry 236 (class 1259 OID 16547)
-- Name: vw_repayment_performance; Type: VIEW; Schema: public; Owner: -
--

CREATE VIEW public.vw_repayment_performance AS
 WITH payment_data AS (
         SELECT r.repayment_id,
            r.loan_id,
            r.scheduled_payment_date,
            r.actual_payment_date,
            r.scheduled_amount,
            r.principal_paid,
            r.interest_paid,
            r.payment_status,
            r.created_at,
            b.sector,
            b.country,
            b.region,
            (date_trunc('month'::text, (r.scheduled_payment_date)::timestamp with time zone))::date AS reporting_month,
                CASE
                    WHEN ((r.actual_payment_date IS NULL) OR (r.actual_payment_date > '2024-12-31'::date)) THEN 'Unpaid'::text
                    WHEN (r.actual_payment_date > r.scheduled_payment_date) THEN 'Late'::text
                    ELSE 'On Time'::text
                END AS status_as_of,
                CASE
                    WHEN (r.actual_payment_date <= '2024-12-31'::date) THEN r.principal_paid
                    ELSE (0)::numeric
                END AS principal_received,
                CASE
                    WHEN (r.actual_payment_date <= '2024-12-31'::date) THEN r.interest_paid
                    ELSE (0)::numeric
                END AS interest_received
           FROM ((public.repayments r
             JOIN public.loans l ON ((r.loan_id = l.loan_id)))
             JOIN public.borrowers b ON ((l.borrower_id = b.borrower_id)))
          WHERE (r.scheduled_payment_date <= '2024-12-31'::date)
        )
 SELECT reporting_month,
    sector,
    country,
    region,
    count(*) AS scheduled_payments,
    count(*) FILTER (WHERE (status_as_of = 'On Time'::text)) AS on_time_payments,
    count(*) FILTER (WHERE (status_as_of = 'Late'::text)) AS late_payments,
    count(*) FILTER (WHERE (status_as_of = 'Unpaid'::text)) AS unpaid_payments,
    sum(scheduled_amount) AS scheduled_value,
    sum(principal_received) AS principal_received,
    sum(interest_received) AS interest_received,
    sum((principal_received + interest_received)) AS total_collections,
    (sum(scheduled_amount) - sum((principal_received + interest_received))) AS unpaid_amount,
    round((((count(*) FILTER (WHERE (status_as_of = 'On Time'::text)))::numeric * 100.0) / (NULLIF(count(*), 0))::numeric), 2) AS on_time_payment_pct,
    round((((count(*) FILTER (WHERE (status_as_of = 'Unpaid'::text)))::numeric * 100.0) / (NULLIF(count(*), 0))::numeric), 2) AS unpaid_payment_pct,
    round(((sum((principal_received + interest_received)) * (100)::numeric) / NULLIF(sum(scheduled_amount), (0)::numeric)), 2) AS collection_efficiency_pct
   FROM payment_data
  GROUP BY reporting_month, sector, country, region;


--
-- TOC entry 237 (class 1259 OID 16552)
-- Name: vw_executive_kpis; Type: VIEW; Schema: public; Owner: -
--

CREATE VIEW public.vw_executive_kpis AS
 WITH portfolio AS (
         SELECT count(*) AS total_loans,
            count(DISTINCT vw_credit_risk_snapshot.borrower_id) AS total_borrowers,
            sum(vw_credit_risk_snapshot.loan_amount) AS original_investment,
            sum(vw_credit_risk_snapshot.outstanding_exposure) AS total_exposure,
            sum(vw_credit_risk_snapshot.principal_repaid) AS principal_recovered,
            sum(vw_credit_risk_snapshot.interest_received) AS interest_income,
            sum(vw_credit_risk_snapshot.expected_credit_loss) AS total_ecl,
            round(((sum((vw_credit_risk_snapshot.pd * vw_credit_risk_snapshot.outstanding_exposure)) * (100)::numeric) / NULLIF(sum(vw_credit_risk_snapshot.outstanding_exposure), (0)::numeric)), 2) AS weighted_pd_pct,
            round(((sum((vw_credit_risk_snapshot.interest_rate * vw_credit_risk_snapshot.outstanding_exposure)) * (100)::numeric) / NULLIF(sum(vw_credit_risk_snapshot.outstanding_exposure), (0)::numeric)), 2) AS weighted_interest_rate_pct,
            count(*) FILTER (WHERE (vw_credit_risk_snapshot.watchlist_flag = true)) AS watchlist_loans,
            count(*) FILTER (WHERE (vw_credit_risk_snapshot.risk_category = ANY (ARRAY['High'::text, 'Very High'::text]))) AS high_risk_loans,
            sum(vw_credit_risk_snapshot.outstanding_exposure) FILTER (WHERE (vw_credit_risk_snapshot.risk_category = ANY (ARRAY['High'::text, 'Very High'::text]))) AS high_risk_exposure
           FROM public.vw_credit_risk_snapshot
        ), collections AS (
         SELECT sum(vw_repayment_performance.scheduled_payments) AS scheduled_payments,
            sum(vw_repayment_performance.on_time_payments) AS on_time_payments,
            sum(vw_repayment_performance.unpaid_payments) AS unpaid_payments,
            sum(vw_repayment_performance.scheduled_value) AS scheduled_value,
            sum(vw_repayment_performance.total_collections) AS total_collections,
            sum(vw_repayment_performance.unpaid_amount) AS unpaid_amount
           FROM public.vw_repayment_performance
        )
 SELECT '2024-12-31'::date AS reporting_date,
    p.total_loans,
    p.total_borrowers,
    p.original_investment,
    p.total_exposure,
    p.principal_recovered,
    p.interest_income,
    p.total_ecl,
    p.weighted_pd_pct,
    p.weighted_interest_rate_pct,
    p.watchlist_loans,
    p.high_risk_loans,
    p.high_risk_exposure,
    c.scheduled_payments,
    c.on_time_payments,
    c.unpaid_payments,
    c.scheduled_value,
    c.total_collections,
    c.unpaid_amount,
    round(((p.total_ecl * (100)::numeric) / NULLIF(p.total_exposure, (0)::numeric)), 2) AS expected_loss_pct,
    round(((p.principal_recovered * (100)::numeric) / NULLIF(p.original_investment, (0)::numeric)), 2) AS capital_recovery_pct,
    round(((c.on_time_payments * 100.0) / NULLIF(c.scheduled_payments, (0)::numeric)), 2) AS on_time_payment_pct,
    round(((c.total_collections * (100)::numeric) / NULLIF(c.scheduled_value, (0)::numeric)), 2) AS collection_efficiency_pct,
    round(((p.high_risk_exposure * (100)::numeric) / NULLIF(p.total_exposure, (0)::numeric)), 2) AS high_risk_exposure_pct,
    round((((p.watchlist_loans)::numeric * 100.0) / (NULLIF(p.total_loans, 0))::numeric), 2) AS watchlist_pct
   FROM (portfolio p
     CROSS JOIN collections c);


--
-- TOC entry 235 (class 1259 OID 16542)
-- Name: vw_geographic_exposure; Type: VIEW; Schema: public; Owner: -
--

CREATE VIEW public.vw_geographic_exposure AS
 SELECT reporting_date,
    region,
    country,
    count(*) AS total_loans,
    count(DISTINCT borrower_id) AS total_borrowers,
    sum(loan_amount) AS original_investment,
    sum(outstanding_exposure) AS total_exposure,
    sum(expected_credit_loss) AS total_ecl,
    round(((sum(outstanding_exposure) * (100)::numeric) / NULLIF(sum(sum(outstanding_exposure)) OVER (PARTITION BY reporting_date), (0)::numeric)), 2) AS portfolio_weight_pct,
    round(((sum((pd * outstanding_exposure)) * (100)::numeric) / NULLIF(sum(outstanding_exposure), (0)::numeric)), 2) AS weighted_pd_pct,
    round(((sum(expected_credit_loss) * (100)::numeric) / NULLIF(sum(outstanding_exposure), (0)::numeric)), 2) AS expected_loss_pct,
    count(*) FILTER (WHERE (watchlist_flag = true)) AS watchlist_loans,
    count(*) FILTER (WHERE (risk_category = ANY (ARRAY['High'::text, 'Very High'::text]))) AS high_risk_loans
   FROM public.vw_credit_risk_snapshot
  GROUP BY reporting_date, region, country;


--
-- TOC entry 239 (class 1259 OID 16562)
-- Name: vw_ml_prediction_dataset; Type: VIEW; Schema: public; Owner: -
--

CREATE VIEW public.vw_ml_prediction_dataset AS
 WITH historical_features AS (
         SELECT repayments.loan_id,
            count(*) AS historical_payments,
            count(*) FILTER (WHERE ((repayments.actual_payment_date < '2025-01-01'::date) AND (repayments.actual_payment_date <= repayments.scheduled_payment_date))) AS historical_on_time,
            count(*) FILTER (WHERE ((repayments.actual_payment_date < '2025-01-01'::date) AND (repayments.actual_payment_date > repayments.scheduled_payment_date))) AS historical_late,
            count(*) FILTER (WHERE ((repayments.actual_payment_date IS NULL) OR (repayments.actual_payment_date >= '2025-01-01'::date))) AS historical_unpaid
           FROM public.repayments
          WHERE (repayments.scheduled_payment_date < '2025-01-01'::date)
          GROUP BY repayments.loan_id
        ), future_outcomes AS (
         SELECT repayments.loan_id,
            count(*) FILTER (WHERE ((repayments.payment_status)::text = 'Missed'::text)) AS future_missed_payments
           FROM public.repayments
          WHERE ((repayments.scheduled_payment_date >= '2025-01-01'::date) AND (repayments.scheduled_payment_date < '2025-04-01'::date))
          GROUP BY repayments.loan_id
         HAVING ((count(*) = 3) AND (count(DISTINCT date_trunc('month'::text, (repayments.scheduled_payment_date)::timestamp with time zone)) = 3))
        )
 SELECT l.loan_id,
    l.borrower_id,
    l.loan_amount,
    l.interest_rate,
    l.loan_type,
    l.interest_type,
    h.historical_payments,
    h.historical_on_time,
    h.historical_late,
    h.historical_unpaid,
    round(((100.0 * (h.historical_late)::numeric) / (h.historical_payments)::numeric), 4) AS historical_late_pct,
    round(((100.0 * (h.historical_unpaid)::numeric) / (h.historical_payments)::numeric), 4) AS historical_unpaid_pct,
        CASE
            WHEN (f.future_missed_payments > 0) THEN 1
            ELSE 0
        END AS missed_payment_target
   FROM ((public.loans l
     JOIN historical_features h ON ((l.loan_id = h.loan_id)))
     JOIN future_outcomes f ON ((l.loan_id = f.loan_id)))
  WHERE (l.origination_date < '2025-01-01'::date);


--
-- TOC entry 234 (class 1259 OID 16537)
-- Name: vw_sector_exposure; Type: VIEW; Schema: public; Owner: -
--

CREATE VIEW public.vw_sector_exposure AS
 SELECT reporting_date,
    sector,
    count(*) AS total_loans,
    count(DISTINCT borrower_id) AS total_borrowers,
    sum(loan_amount) AS original_investment,
    sum(outstanding_exposure) AS total_exposure,
    sum(expected_credit_loss) AS total_ecl,
    round(((sum(outstanding_exposure) * (100)::numeric) / NULLIF(sum(sum(outstanding_exposure)) OVER (), (0)::numeric)), 2) AS portfolio_weight_pct,
    round(((sum((pd * outstanding_exposure)) * (100)::numeric) / NULLIF(sum(outstanding_exposure), (0)::numeric)), 2) AS weighted_pd_pct,
    round(((sum(expected_credit_loss) * (100)::numeric) / NULLIF(sum(outstanding_exposure), (0)::numeric)), 2) AS expected_loss_pct,
    round(((sum((interest_rate * outstanding_exposure)) * (100)::numeric) / NULLIF(sum(outstanding_exposure), (0)::numeric)), 2) AS weighted_interest_rate_pct,
    count(*) FILTER (WHERE (watchlist_flag = true)) AS watchlist_loans,
    count(*) FILTER (WHERE (risk_category = ANY (ARRAY['High'::text, 'Very High'::text]))) AS high_risk_loans
   FROM public.vw_credit_risk_snapshot
  GROUP BY reporting_date, sector;


--
-- TOC entry 238 (class 1259 OID 16557)
-- Name: vw_stress_testing; Type: VIEW; Schema: public; Owner: -
--

CREATE VIEW public.vw_stress_testing AS
 WITH scenarios AS (
         SELECT s.scenario_name,
            s.pd_multiplier,
            s.lgd_increase,
            s.interest_rate_shock
           FROM ( VALUES ('Baseline'::text,1.0,0.00,0.000), ('Adverse'::text,1.5,0.10,0.015), ('Severe'::text,2.5,0.20,0.030)) s(scenario_name, pd_multiplier, lgd_increase, interest_rate_shock)
        ), stressed_portfolio AS (
         SELECT p.loan_id,
            p.borrower_id,
            p.reporting_date,
            p.sector,
            p.country,
            p.region,
            p.credit_rating,
            p.interest_type,
            s.scenario_name,
            p.outstanding_exposure,
            p.expected_credit_loss AS baseline_ecl,
            p.pd AS baseline_pd,
            p.lgd AS baseline_lgd,
            LEAST(1.0, (p.pd * s.pd_multiplier)) AS stressed_pd,
            LEAST(1.0, (p.lgd + s.lgd_increase)) AS stressed_lgd,
            (p.interest_rate +
                CASE
                    WHEN ((p.interest_type)::text = 'Floating'::text) THEN s.interest_rate_shock
                    ELSE (0)::numeric
                END) AS stressed_interest_rate,
                CASE
                    WHEN ((p.interest_type)::text = 'Floating'::text) THEN round((p.outstanding_exposure * s.interest_rate_shock), 2)
                    ELSE (0)::numeric
                END AS additional_annual_interest_burden
           FROM (public.vw_credit_risk_snapshot p
             CROSS JOIN scenarios s)
        ), loss_calculation AS (
         SELECT stressed_portfolio.loan_id,
            stressed_portfolio.borrower_id,
            stressed_portfolio.reporting_date,
            stressed_portfolio.sector,
            stressed_portfolio.country,
            stressed_portfolio.region,
            stressed_portfolio.credit_rating,
            stressed_portfolio.interest_type,
            stressed_portfolio.scenario_name,
            stressed_portfolio.outstanding_exposure,
            stressed_portfolio.baseline_ecl,
            stressed_portfolio.baseline_pd,
            stressed_portfolio.baseline_lgd,
            stressed_portfolio.stressed_pd,
            stressed_portfolio.stressed_lgd,
            stressed_portfolio.stressed_interest_rate,
            stressed_portfolio.additional_annual_interest_burden,
            round(((stressed_portfolio.stressed_pd * stressed_portfolio.stressed_lgd) * stressed_portfolio.outstanding_exposure), 2) AS stressed_ecl
           FROM stressed_portfolio
        )
 SELECT loan_id,
    borrower_id,
    reporting_date,
    sector,
    country,
    region,
    credit_rating,
    interest_type,
    scenario_name,
    outstanding_exposure,
    baseline_ecl,
    baseline_pd,
    baseline_lgd,
    stressed_pd,
    stressed_lgd,
    stressed_interest_rate,
    additional_annual_interest_burden,
    stressed_ecl,
    (stressed_ecl - baseline_ecl) AS incremental_credit_loss,
    round(((stressed_ecl * (100)::numeric) / NULLIF(outstanding_exposure, (0)::numeric)), 2) AS stressed_loss_pct
   FROM loss_calculation;


--
-- TOC entry 4956 (class 2606 OID 16503)
-- Name: borrower_financials borrower_financials_borrower_id_reporting_date_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.borrower_financials
    ADD CONSTRAINT borrower_financials_borrower_id_reporting_date_key UNIQUE (borrower_id, reporting_date);


--
-- TOC entry 4958 (class 2606 OID 16501)
-- Name: borrower_financials borrower_financials_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.borrower_financials
    ADD CONSTRAINT borrower_financials_pkey PRIMARY KEY (financial_id);


--
-- TOC entry 4946 (class 2606 OID 16402)
-- Name: borrowers borrowers_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.borrowers
    ADD CONSTRAINT borrowers_pkey PRIMARY KEY (borrower_id);


--
-- TOC entry 4952 (class 2606 OID 16477)
-- Name: credit_risk_assessments credit_risk_assessments_loan_id_assessment_date_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.credit_risk_assessments
    ADD CONSTRAINT credit_risk_assessments_loan_id_assessment_date_key UNIQUE (loan_id, assessment_date);


--
-- TOC entry 4954 (class 2606 OID 16475)
-- Name: credit_risk_assessments credit_risk_assessments_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.credit_risk_assessments
    ADD CONSTRAINT credit_risk_assessments_pkey PRIMARY KEY (assessment_id);


--
-- TOC entry 4960 (class 2606 OID 16521)
-- Name: economic_indicators economic_indicators_country_reporting_date_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.economic_indicators
    ADD CONSTRAINT economic_indicators_country_reporting_date_key UNIQUE (country, reporting_date);


--
-- TOC entry 4962 (class 2606 OID 16519)
-- Name: economic_indicators economic_indicators_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.economic_indicators
    ADD CONSTRAINT economic_indicators_pkey PRIMARY KEY (indicator_id);


--
-- TOC entry 4948 (class 2606 OID 16426)
-- Name: loans loans_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.loans
    ADD CONSTRAINT loans_pkey PRIMARY KEY (loan_id);


--
-- TOC entry 4950 (class 2606 OID 16451)
-- Name: repayments repayments_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.repayments
    ADD CONSTRAINT repayments_pkey PRIMARY KEY (repayment_id);


--
-- TOC entry 4966 (class 2606 OID 16504)
-- Name: borrower_financials borrower_financials_borrower_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.borrower_financials
    ADD CONSTRAINT borrower_financials_borrower_id_fkey FOREIGN KEY (borrower_id) REFERENCES public.borrowers(borrower_id);


--
-- TOC entry 4965 (class 2606 OID 16478)
-- Name: credit_risk_assessments credit_risk_assessments_loan_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.credit_risk_assessments
    ADD CONSTRAINT credit_risk_assessments_loan_id_fkey FOREIGN KEY (loan_id) REFERENCES public.loans(loan_id);


--
-- TOC entry 4963 (class 2606 OID 16427)
-- Name: loans loans_borrower_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.loans
    ADD CONSTRAINT loans_borrower_id_fkey FOREIGN KEY (borrower_id) REFERENCES public.borrowers(borrower_id);


--
-- TOC entry 4964 (class 2606 OID 16452)
-- Name: repayments repayments_loan_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.repayments
    ADD CONSTRAINT repayments_loan_id_fkey FOREIGN KEY (loan_id) REFERENCES public.loans(loan_id);


-- Completed on 2026-12-13 13:19:55

--
-- PostgreSQL database dump complete
--

\unrestrict syHfsebIs75lydbMCmMgoPijCBOR07BmMU8bg3g5O33V3JZtNF4OeD2jghBPaaX

