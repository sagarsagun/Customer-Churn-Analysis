from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / "data"
customers = pd.read_csv(DATA_DIR / "customers.csv")

total = len(customers)
churned = int(customers["churn_actual"].sum())
churn_rate = round(100.0 * churned / total, 2)

total_rev = round(float(customers["MonthlyCharges"].sum()), 2)
rev_lost = round(float(customers.loc[customers["churn_actual"] == 1, "MonthlyCharges"].sum()), 2)
rev_lost_pct = round(100.0 * rev_lost / total_rev, 2)

active = int((customers["status"] == "Active").sum())
active_high = customers[(customers["status"] == "Active") & (customers["risk_band"] == "High")]
active_high_count = len(active_high)
active_high_rev = round(float(active_high["MonthlyCharges"].sum()), 2)

band_counts = customers["risk_band"].value_counts().to_dict()

assert total == 7043, f"Expected 7043, got {total}"
assert churned == 1869, f"Expected 1869, got {churned}"
assert churn_rate == 26.54, f"Expected 26.54, got {churn_rate}"
assert rev_lost == 139130.85, f"Expected 139130.85, got {rev_lost}"
assert total_rev == 456116.60, f"Expected 456116.60, got {total_rev}"
assert rev_lost_pct == 30.50, f"Expected 30.50, got {rev_lost_pct}"
assert active == 5174, f"Expected 5174, got {active}"
assert active_high_count == 1033, f"Expected 1033, got {active_high_count}"
assert active_high_rev == 79411.50, f"Expected 79411.50, got {active_high_rev}"
assert band_counts.get("High") == 2373, f"Expected High=2373, got {band_counts.get('High')}"
assert band_counts.get("Medium") == 1406, f"Expected Medium=1406, got {band_counts.get('Medium')}"
assert band_counts.get("Low") == 3264, f"Expected Low=3264, got {band_counts.get('Low')}"

print("All KPI assertions passed!")
print(f"Total: {total} | Churned: {churned} ({churn_rate}%)")
print(f"Monthly revenue lost to churn: {rev_lost:.2f} ({rev_lost_pct}% of {total_rev:.2f})")
print(f"Active: {active} | Active High-risk: {active_high_count} | Revenue of active high-risk: {active_high_rev:.2f}")
print(f"Risk bands: High={band_counts['High']}, Medium={band_counts['Medium']}, Low={band_counts['Low']}")
