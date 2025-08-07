import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from joblib import dump

# Sample dataset
data = pd.DataFrame({
    "Quiz_Score": [80, 55, 70, 30, 90, 45, 60],
    "Time_Spent": [45, 30, 50, 20, 60, 25, 40],
    "Feedback_Rating": [8, 6, 7, 4, 9, 5, 6],
    "Dropout_Risk": [0, 1, 0, 1, 0, 1, 0]
})

X = data[["Quiz_Score", "Time_Spent", "Feedback_Rating"]]
y = data["Dropout_Risk"]

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# Save model
dump(model, "dropout_model.joblib")
