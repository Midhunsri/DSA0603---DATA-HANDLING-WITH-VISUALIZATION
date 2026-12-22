# Set 1 - Question 3: Cleveland dot plot of average cost per kWh
# Keep EV_Charging_Sessions.csv in the same folder as this program.

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("EV_Charging_Sessions.csv")
df["Cost_per_kWh"] = df["Cost_Rs"] / df["Energy_kWh"]

city_cost = (df.groupby("Station_City")["Cost_per_kWh"]
             .mean()
             .sort_values(ascending=False))

plt.figure(figsize=(8, 5))
plt.hlines(y=city_cost.index, xmin=0, xmax=city_cost.values, color="gray")
plt.scatter(city_cost.values, city_cost.index, color="red", s=70, zorder=3)

plt.title("Average Charging Cost per kWh by City")
plt.xlabel("Average Cost (Rs per kWh)")
plt.ylabel("Station City")
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()

print("Average cost per kWh by city:")
print(city_cost.round(2))
