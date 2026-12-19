-- 
-- Telco Customer Churn Analysis (SQLite)
-- Table: customers (loaded from data/processed/telco_clean.csv)
-- 

-- Q1: What is the overall customer churn rate (total customers, churned customers, churn rate %)?
SELECT
    COUNT(*) AS total_customers,
    SUM(Churn_flag) AS churned_customers,
    ROUND(100.0 * SUM(Churn_flag) / COUNT(*), 2) AS churn_rate_pct
FROM customers;

-- Q2a: What is the churn rate by Contract?
SELECT
    Contract,
    COUNT(*) AS total_customers,
    SUM(Churn_flag) AS churned_customers,
    ROUND(100.0 * SUM(Churn_flag) / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY Contract
ORDER BY churn_rate_pct DESC;

-- Q2b: What is the churn rate by tenure_bucket?
SELECT
    tenure_bucket,
    COUNT(*) AS total_customers,
    SUM(Churn_flag) AS churned_customers,
    ROUND(100.0 * SUM(Churn_flag) / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY tenure_bucket
ORDER BY
    CASE tenure_bucket
        WHEN '0-12' THEN 1
        WHEN '13-24' THEN 2
        WHEN '25-48' THEN 3
        WHEN '49-72' THEN 4
    END;

-- Q2c: What is the churn rate by PaymentMethod?
SELECT
    PaymentMethod,
    COUNT(*) AS total_customers,
    SUM(Churn_flag) AS churned_customers,
    ROUND(100.0 * SUM(Churn_flag) / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY PaymentMethod
ORDER BY churn_rate_pct DESC;

-- Q2d: What is the churn rate by InternetService?
SELECT
    InternetService,
    COUNT(*) AS total_customers,
    SUM(Churn_flag) AS churned_customers,
    ROUND(100.0 * SUM(Churn_flag) / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY InternetService
ORDER BY churn_rate_pct DESC;

-- Q3: What is the monthly revenue lost to churn (SUM(MonthlyCharges) of churned customers) and its % of total monthly revenue?
SELECT
    ROUND(SUM(CASE WHEN Churn_flag = 1 THEN MonthlyCharges ELSE 0 END), 2) AS monthly_revenue_lost_to_churn,
    ROUND(SUM(MonthlyCharges), 2) AS total_monthly_revenue,
    ROUND(100.0 * SUM(CASE WHEN Churn_flag = 1 THEN MonthlyCharges ELSE 0 END) / SUM(MonthlyCharges), 2) AS pct_of_total_revenue
FROM customers;

-- Q4: How do customer segments (tenure_bucket + Contract) rank by churn rate using RANK(), alongside segment size?
SELECT
    tenure_bucket || ' + ' || Contract AS segment,
    COUNT(*) AS segment_size,
    SUM(Churn_flag) AS churned_customers,
    ROUND(100.0 * SUM(Churn_flag) / COUNT(*), 2) AS churn_rate_pct,
    RANK() OVER (ORDER BY 1.0 * SUM(Churn_flag) / COUNT(*) DESC) AS churn_rank
FROM customers
GROUP BY tenure_bucket, Contract
ORDER BY churn_rank;

-- Q5: What is the churn rate across tenure buckets built dynamically with a CTE?
WITH tenure_cte AS (
    SELECT
        customerID,
        Churn_flag,
        CASE
            WHEN tenure <= 12 THEN '0-12'
            WHEN tenure <= 24 THEN '13-24'
            WHEN tenure <= 48 THEN '25-48'
            ELSE '49-72'
        END AS cte_tenure_bucket
    FROM customers
)
SELECT
    cte_tenure_bucket AS tenure_bucket,
    COUNT(*) AS total_customers,
    SUM(Churn_flag) AS churned_customers,
    ROUND(100.0 * SUM(Churn_flag) / COUNT(*), 2) AS churn_rate_pct
FROM tenure_cte
GROUP BY cte_tenure_bucket
ORDER BY
    CASE cte_tenure_bucket
        WHEN '0-12' THEN 1
        WHEN '13-24' THEN 2
        WHEN '25-48' THEN 3
        WHEN '49-72' THEN 4
    END;

-- Q6: What is the monthly revenue lost to churn by segment (tenure_bucket + Contract)?
SELECT
    tenure_bucket || ' + ' || Contract AS segment,
    COUNT(*) AS segment_size,
    SUM(Churn_flag) AS churned_customers,
    ROUND(SUM(CASE WHEN Churn_flag = 1 THEN MonthlyCharges ELSE 0 END), 2) AS monthly_revenue_lost_to_churn,
    ROUND(SUM(MonthlyCharges), 2) AS segment_total_monthly_revenue,
    ROUND(100.0 * SUM(CASE WHEN Churn_flag = 1 THEN MonthlyCharges ELSE 0 END) / SUM(MonthlyCharges), 2) AS pct_revenue_lost_to_churn
FROM customers
GROUP BY tenure_bucket, Contract
ORDER BY monthly_revenue_lost_to_churn DESC;
