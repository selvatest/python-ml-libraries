import pandas as pd
print(pd.__version__)
print(pd.__file__)
print(pd.read_csv)

df = pd.read_csv("../input/student_scores.csv")
print(df.head())
print(df["hours_studied"].mean())
