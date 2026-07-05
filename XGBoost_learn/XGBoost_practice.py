import pandas as pd
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

df = pd.read_csv("../input/student_scores.csv")

X = df[["hours_studied"]]
y = df["exam_score"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = xgb.XGBRegressor(n_estimators=100, max_depth=3, learning_rate=0.1)
model.fit(X_train, y_train)

pred = model.predict(X_test)

print("Predictions:", pred)
print("Actual:", y_test.values)
print("MAE:", mean_absolute_error(y_test, pred))
print("R2:", r2_score(y_test, pred))