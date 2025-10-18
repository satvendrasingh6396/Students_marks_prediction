import pandas as pd 
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression  


df = pd.read_csv("student_scores.csv")
print(df.head())
print(df.tail())

plt.bar(df["Hours"], df["Scores"])
plt.xlabel("Hours ")
plt.ylabel("Scores ") 
plt.title("Hours vs Scores")      
plt.show()



X = df[["Hours"]]
y = df[["Scores"]]
model= LinearRegression()
model.fit(X, y)


Hours = float(input("Enter the hours studied : "))
predicted_score = model.predict([[Hours]])
print(f"Predicted Score for studying {"Hours"} Hours: {predicted_score[0][0] :.2f}")