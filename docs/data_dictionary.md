# Telco Customer Churn — Data Dictionary

Source file: `data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv` (7,043 rows, 21 columns).

| Column | Dtype | Example Values | Meaning |
| --- | --- | --- | --- |
| `customerID` | `object` | `'7590-VHVEG'`, `'5575-GNVDE'`, `'3668-QPYBK'` | Unique identifier for each customer. |
| `gender` | `object` | `'Female'`, `'Male'` | Customer's gender. |
| `SeniorCitizen` | `int64` | `0`, `1` | Whether the customer is a senior citizen (`1`) or not (`0`). |
| `Partner` | `object` | `'Yes'`, `'No'` | Whether the customer has a partner. |
| `Dependents` | `object` | `'No'`, `'Yes'` | Whether the customer has dependents. |
| `tenure` | `int64` | `1`, `34`, `2`, `45`, `8` | Number of months the customer has stayed with the company. |
| `PhoneService` | `object` | `'No'`, `'Yes'` | Whether the customer has a phone service. |
| `MultipleLines` | `object` | `'No phone service'`, `'No'`, `'Yes'` | Whether the customer has multiple phone lines. |
| `InternetService` | `object` | `'DSL'`, `'Fiber optic'`, `'No'` | Customer's internet service provider type. |
| `OnlineSecurity` | `object` | `'No'`, `'Yes'`, `'No internet service'` | Whether the customer has online security add-on. |
| `OnlineBackup` | `object` | `'Yes'`, `'No'`, `'No internet service'` | Whether the customer has online backup add-on. |
| `DeviceProtection` | `object` | `'No'`, `'Yes'`, `'No internet service'` | Whether the customer has device protection add-on. |
| `TechSupport` | `object` | `'No'`, `'Yes'`, `'No internet service'` | Whether the customer has tech support add-on. |
| `StreamingTV` | `object` | `'No'`, `'Yes'`, `'No internet service'` | Whether the customer has streaming TV add-on. |
| `StreamingMovies` | `object` | `'No'`, `'Yes'`, `'No internet service'` | Whether the customer has streaming movies add-on. |
| `Contract` | `object` | `'Month-to-month'`, `'One year'`, `'Two year'` | Customer's contract term. |
| `PaperlessBilling` | `object` | `'Yes'`, `'No'` | Whether the customer uses paperless billing. |
| `PaymentMethod` | `object` | `'Electronic check'`, `'Mailed check'`, `'Bank transfer (automatic)'`, `'Credit card (automatic)'` | Customer's payment method. |
| `MonthlyCharges` | `float64` | `29.85`, `56.95`, `53.85`, `42.3`, `70.7` | Amount charged to the customer monthly. |
| `TotalCharges` | `object` | `'29.85'`, `'1889.5'`, `'108.15'` | Total amount charged to the customer (stored as `object`; contains 11 `' '` entries where `tenure == 0`). |
| `Churn` | `object` | `'No'`, `'Yes'` | Target variable: whether the customer churned. |
