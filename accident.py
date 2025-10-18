import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#  Load dataset
data = pd.read_csv("small_accidents_500.csv")  # replace with your CSV
print("Columns:", data.columns)

# Select relevant columns and clean data
data = data[['Start_Lat', 'Start_Lng', 'Severity', 'City']].dropna()
print("Total records after cleaning : ", len(data))

#  Count accidents per city
accidents_per_city = data['City'].value_counts().head(10)  # top 10 cities
print("Top 10 accident-prone cities:\n", accidents_per_city)

#  Visualize top 10 accident-prone cities
plt.figure(figsize=(12,6))
accidents_per_city.plot(kind='bar', color='blue')
plt.title("Top 10 Accident-Prone Cities")
plt.xlabel("City")
plt.ylabel("Number of Accidents")
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()

#  Severity analysis for top city
top_city = accidents_per_city.index[0]
top_city_data = data[data['City'] == top_city]
severity_count = top_city_data['Severity'].value_counts()

plt.figure(figsize=(6,4))
severity_count.plot(kind='bar', color='skyblue')
plt.title(f"Accident Severity in {top_city}")
plt.xlabel("Severity Level")
plt.ylabel("Number of Accidents")
plt.show()


