import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("students.csv")

sns.barplot(data=df, x="Name", y="Marks")

plt.title("Student Performance")
plt.show()