import pandas as pd
import matplotlib.pyplot as plt

url = ("https://archive-api.open-meteo.com/v1/archive"
       "?latitude=31.52&longitude=74.36"
       "&start_date=2025-06-01&end_date=2026-06-30"
       "&daily=temperature_2m_mean&timezone=Asia%2FKarachi")

weather = pd.DataFrame(pd.read_json(url, typ="series")["daily"])
weather["month"] = weather["time"].str[:7]
monthly = weather.groupby("month")["temperature_2m_mean"].mean().round(1)

data = pd.read_csv("lahore_home_electricity.csv")
data["avg_temp_c"] = data["month"].map(monthly)
data.to_csv("electricity_and_temperature.csv", index=False)
print(data)

r = data["units_kwh"].corr(data["avg_temp_c"])
print("Correlation between temperature and units:", round(r, 2))

plt.figure(figsize=(8, 5))
plt.scatter(data["avg_temp_c"], data["units_kwh"])
for i, row in data.iterrows():
    plt.annotate(row["month"], (row["avg_temp_c"], row["units_kwh"]), fontsize=8)
plt.title("Electricity use and temperature, by month")
plt.xlabel("Average temperature in Lahore (°C)")
plt.ylabel("Units used (kWh)")
plt.tight_layout()
plt.savefig("units_vs_temperature.png")
plt.show()
