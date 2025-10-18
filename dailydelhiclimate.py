import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


data = pd.read_csv("DailyDelhiClimateTest.csv")
print(data.head())
print(data.tail())


plt.figure(figsize=(10,5))
plt.plot(data['date'], data['meantemp'], color='red')
plt.title('Daily Average Temperature in Delhi')
plt.xlabel('Date')
plt.ylabel('Mean Temperature (°C)')
plt.show()


