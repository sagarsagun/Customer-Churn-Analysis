# Data Cleaning Log (Phase 2)

Source: `data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv` (unmodified)  
Output: `data/processed/telco_clean.csv`  
Notebook: `notebooks/01_data_cleaning.ipynb`

## Cleaning Decisions & Rationale

1. **Whitespace stripping & category consistency**
   - **Action:** Stripped leading/trailing whitespace across all `object` columns (`str.strip()`).
   - **Reason:** Prevents duplicate categories or hidden whitespace issues in string fields. Verified all categorical columns have consistent, expected values.

2. **`TotalCharges` conversion and blank handling**
   - **Action:** Converted `TotalCharges` from `object` to `float64` using `pd.to_numeric(..., errors='coerce')`, and filled the 11 resulting `NaN` values with `0.0`.
   - **Reason:** All 11 blank entries (`' '`) correspond to customers with `tenure == 0` (new customers who have not yet been billed a full cycle). Filling with `0.0` preserves all 7,043 rows without introducing artificial averages or dropping valid records.

3. **Preserve `"No internet service"` and `"No phone service"`**
   - **Action:** Kept `"No internet service"` and `"No phone service"` as distinct categories in their respective service columns.
   - **Reason:** Preserves the exact service-dependency structure of the dataset for downstream EDA and modeling.

4. **Create `Churn_flag`**
   - **Action:** Mapped `Churn` (`'Yes'` -> `1`, `'No'` -> `0`) into a new integer column `Churn_flag`.
   - **Reason:** Provides a numeric binary target for aggregation, churn-rate calculations, and modeling while retaining the original `Churn` column.

5. **Create `tenure_bucket`**
   - **Action:** Binned `tenure` into `0-12`, `13-24`, `25-48`, and `49-72` months (`pd.cut` with `bins=[-1, 12, 24, 48, 72]`).
   - **Reason:** Enables cohort-level churn analysis across customer lifecycle stages, including `tenure == 0` in the `0-12` bucket.

6. **Retain all columns including `customerID`**
   - **Action:** No columns were dropped.
   - **Reason:** Keeps `customerID` available for record traceability during EDA and feature engineering.
