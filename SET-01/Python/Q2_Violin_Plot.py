# Set 1 - Question 2: Violin plot of charging duration
# Keep EV_Charging_Sessions.csv in the same folder as this program.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("EV_Charging_Sessions.csv")

plt.figure(figsize=(7, 5))
sns.violinplot(data=df, x="Charger_Type", y="Duration_min", inner="quartile")
sns.stripplot(data=df, x="Charger_Type", y="Duration_min",
              jitter=True, color="black", size=6)

plt.title("Charging Duration by Charger Type")
plt.xlabel("Charger Type")
plt.ylabel("Duration (minutes)")
plt.tight_layout()
plt.show()

print(df.groupby("Charger_Type")["Duration_min"].agg(["count", "median", "min", "max"]))
