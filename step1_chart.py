import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("lahore_home_electricity.csv")
data["rs_per_unit"] = data["bill_rs"] / data["units_kwh"]
print(data.round(1))

plt.figure(figsize=(10, 5))
plt.bar(data["month"], data["units_kwh"])
plt.title("Electricity used by my family's rented home in Lahore")
plt.xlabel("Month")
plt.ylabel("Units used (kWh)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_units.png")
plt.show()
