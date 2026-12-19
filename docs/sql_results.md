# SQL Analysis Results (Phase 4)

Database: data/processed/churn.db (table: customers, 7,043 rows)

## Q1: What is the overall customer churn rate (total customers, churned customers, churn rate %)?

| total_customers | churned_customers | churn_rate_pct |
| --- | --- | --- |
| 7043 | 1869 | 26.54 |


## Q2a: What is the churn rate by Contract?

| Contract | total_customers | churned_customers | churn_rate_pct |
| --- | --- | --- | --- |
| Month-to-month | 3875 | 1655 | 42.71 |
| One year | 1473 | 166 | 11.27 |
| Two year | 1695 | 48 | 2.83 |


## Q2b: What is the churn rate by tenure_bucket?

| tenure_bucket | total_customers | churned_customers | churn_rate_pct |
| --- | --- | --- | --- |
| 0-12 | 2186 | 1037 | 47.44 |
| 13-24 | 1024 | 294 | 28.71 |
| 25-48 | 1594 | 325 | 20.39 |
| 49-72 | 2239 | 213 | 9.51 |


## Q2c: What is the churn rate by PaymentMethod?

| PaymentMethod | total_customers | churned_customers | churn_rate_pct |
| --- | --- | --- | --- |
| Electronic check | 2365 | 1071 | 45.29 |
| Mailed check | 1612 | 308 | 19.11 |
| Bank transfer (automatic) | 1544 | 258 | 16.71 |
| Credit card (automatic) | 1522 | 232 | 15.24 |


## Q2d: What is the churn rate by InternetService?

| InternetService | total_customers | churned_customers | churn_rate_pct |
| --- | --- | --- | --- |
| Fiber optic | 3096 | 1297 | 41.89 |
| DSL | 2421 | 459 | 18.96 |
| No | 1526 | 113 | 7.4 |


## Q3: What is the monthly revenue lost to churn (SUM(MonthlyCharges) of churned customers) and its % of total monthly revenue?

| monthly_revenue_lost_to_churn | total_monthly_revenue | pct_of_total_revenue |
| --- | --- | --- |
| 139130.85 | 456116.6 | 30.5 |


## Q4: How do customer segments (tenure_bucket + Contract) rank by churn rate using RANK(), alongside segment size?

| segment | segment_size | churned_customers | churn_rate_pct | churn_rank |
| --- | --- | --- | --- | --- |
| 0-12 + Month-to-month | 1994 | 1024 | 51.35 | 1 |
| 13-24 + Month-to-month | 737 | 278 | 37.72 | 2 |
| 25-48 + Month-to-month | 802 | 264 | 32.92 | 3 |
| 49-72 + Month-to-month | 342 | 89 | 26.02 | 4 |
| 49-72 + One year | 634 | 82 | 12.93 | 5 |
| 25-48 + One year | 518 | 55 | 10.62 | 6 |
| 0-12 + One year | 124 | 13 | 10.48 | 7 |
| 13-24 + One year | 197 | 16 | 8.12 | 8 |
| 49-72 + Two year | 1263 | 42 | 3.33 | 9 |
| 25-48 + Two year | 274 | 6 | 2.19 | 10 |
| 0-12 + Two year | 68 | 0 | 0.0 | 11 |
| 13-24 + Two year | 90 | 0 | 0.0 | 11 |


## Q5: What is the churn rate across tenure buckets built dynamically with a CTE?

| tenure_bucket | total_customers | churned_customers | churn_rate_pct |
| --- | --- | --- | --- |
| 0-12 | 2186 | 1037 | 47.44 |
| 13-24 | 1024 | 294 | 28.71 |
| 25-48 | 1594 | 325 | 20.39 |
| 49-72 | 2239 | 213 | 9.51 |


## Q6: What is the monthly revenue lost to churn by segment (tenure_bucket + Contract)?

| segment | segment_size | churned_customers | monthly_revenue_lost_to_churn | segment_total_monthly_revenue | pct_revenue_lost_to_churn |
| --- | --- | --- | --- | --- | --- |
| 0-12 + Month-to-month | 1994 | 1024 | 68301.45 | 116086.5 | 58.84 |
| 25-48 + Month-to-month | 802 | 264 | 22557.0 | 60904.05 | 37.04 |
| 13-24 + Month-to-month | 737 | 278 | 21980.3 | 51081.15 | 43.03 |
| 49-72 + Month-to-month | 342 | 89 | 8008.35 | 29222.45 | 27.4 |
| 49-72 + One year | 634 | 82 | 7842.95 | 50443.3 | 15.55 |
| 25-48 + One year | 518 | 55 | 4521.35 | 32093.3 | 14.09 |
| 49-72 + Two year | 1263 | 42 | 3781.15 | 85897.95 | 4.4 |
| 13-24 + One year | 197 | 16 | 1101.35 | 8841.1 | 12.46 |
| 0-12 + One year | 124 | 13 | 652.8 | 4438.9 | 14.71 |
| 25-48 + Two year | 274 | 6 | 384.15 | 12095.95 | 3.18 |
| 0-12 + Two year | 68 | 0 | 0.0 | 2104.35 | 0.0 |
| 13-24 + Two year | 90 | 0 | 0.0 | 2907.6 | 0.0 |

