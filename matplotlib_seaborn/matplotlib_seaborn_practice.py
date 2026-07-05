import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

df = pd.read_csv("../input/student_scores.csv")
sns.scatterplot(data=df, x="hours_studied", y="exam_score")
plt.show()