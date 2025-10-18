import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression


data = pd.read_csv("diabetes (1).csv")


X = data.drop("Outcome", axis=1)
y = data["Outcome"]


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


model = LogisticRegression(max_iter=200)  
model.fit(X_train, y_train)


print("Model Accuracy:", model.score(X_test, y_test))



print("\nEnter your details for quick prediction:")
G = int(input("Glucose level: "))
BP = int(input("Blood Pressure: "))
BMI = int(input("BMI: "))
AGE = int(input("Age: "))


sample = [[0, G, BP, 0, 0, BMI, 0.5, AGE]]

if model.predict(sample)[0] == 1:
    print("⚠️  Risk of Diabetes.")
else:
    print("✅  No Diabetes risk.")
