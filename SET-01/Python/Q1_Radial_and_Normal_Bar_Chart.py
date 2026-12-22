# SET 01 - Question 1
# Radial Bar Chart and Normal Bar Chart

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Sample EV charging session data shown in the Google Colab screenshots
data = {
    'Station_City': ['Chennai', 'Bengaluru', 'Chennai',
                     'Hyderabad', 'Bengaluru', 'Hyderabad'],
    'Charger_Type': ['Fast', 'Slow', 'Fast', 'Slow', 'Fast', 'Fast'],
    'Start_Hour': [8, 14, 19, 22, 18, 7],
    'Energy_kWh': [32.5, 18.2, 40.1, 15.6, 36.8, 28.4],
    'Duration_min': [45, 120, 55, 150, 50, 40],
    'Cost_Rs': [520, 260, 640, 230, 590, 455]
}

df = pd.DataFrame(data)
print(df)

# Radial bar chart and normal bar chart
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1, projection='polar')
plt.bar(df['Start_Hour'], df['Energy_kWh'])
plt.title('Radial Bar Chart')

plt.subplot(1, 2, 2)
plt.bar(df['Start_Hour'], df['Energy_kWh'])
plt.xlabel('Start Hour')
plt.ylabel('Energy (kWh)')
plt.title('Normal Bar Chart')

plt.tight_layout()
plt.show()
