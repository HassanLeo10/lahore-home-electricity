import pandas as pd

data = pd.read_csv("electricity_and_temperature.csv")
year = data[data["month"] >= "2025-07"].copy()
year["rs_per_unit"] = year["bill_rs"] / year["units_kwh"]

# 1. Normal use: average of four mild months with no AC and no heater
mild = ["2025-11", "2025-12", "2026-02", "2026-03"]
normal = year[year["month"].isin(mild)]["units_kwh"].mean()
print("Normal use per month:", round(normal), "units")

# 2. Extra use in the warm months
warm = year[~year["month"].isin(mild + ["2026-01"])].copy()
warm["extra_units"] = warm["units_kwh"] - normal
warm["extra_rs"] = warm["extra_units"] * warm["rs_per_unit"]
print("Warm-weather extra:", round(warm["extra_units"].sum()), "units, Rs", round(warm["extra_rs"].sum()))

# 3. ASSUMPTIONS - change these numbers to test them
ac_share = 0.80          # part of the warm-weather extra that is AC (my guess)
saving_per_degree = 0.06 # up to 6% per degree C (India's Bureau of Energy Efficiency)
degrees_up = 2           # raise the AC setting by 2 degrees
hours_now = 12           # AC hours per day now
hours_new = 10           # AC hours per day after the change

# 4. Savings per year
ac_rs = warm["extra_rs"].sum() * ac_share
save_temp = ac_rs * saving_per_degree * degrees_up
save_hours = ac_rs * (1 - hours_new / hours_now)
left = (1 - saving_per_degree * degrees_up) * (hours_new / hours_now)
save_both = ac_rs * (1 - left)
total = year["bill_rs"].sum()

print("Total bill for the year: Rs", total)
print("Raise AC by", degrees_up, "degrees: save Rs", round(save_temp), "=", round(100 * save_temp / total, 1), "%")
print("Run AC", hours_now - hours_new, "hours less: save Rs", round(save_hours), "=", round(100 * save_hours / total, 1), "%")
print("Do both: save Rs", round(save_both), "=", round(100 * save_both / total, 1), "%")
