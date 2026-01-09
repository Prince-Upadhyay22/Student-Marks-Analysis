import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("StudentsPerformance.csv")

print("First 5 rows of data:")
print(df.head(),"\n")

subjects=["math score","reading score","writing score"]

for subj in subjects:
    print(f"Subject: {subj}")
    print(f"  Average: {df[subj].mean():.2f}")
    print(f"  Max: {df[subj].max()}")
    print(f"  Min: {df[subj].min()}\n")

agg_stats = df[subjects].agg(['mean', 'max', 'min'])
print("Aggregate stats (mean, max, min):")
print(agg_stats, "\n")

df["average_score"] = df[subjects].mean(axis=1)
df["total_score"] = df[subjects].sum(axis=1)

plt.figure(figsize=(8, 5))
agg_stats.loc['mean'].plot(kind='bar', color=['skyblue','orange','green'])
plt.title("Average Score by Subject")
plt.ylabel("Average Marks")
plt.xlabel("Subject")
plt.xticks(rotation=0)
plt.grid(axis='y')
plt.show()

plt.figure(figsize=(8, 5))
agg_stats.loc['max'].plot(kind='bar', color=['navy','red','purple'])
plt.title("Max Score by Subject")
plt.ylabel("Max Marks")
plt.xlabel("Subject")
plt.xticks(rotation=0)
plt.grid(axis='y')
plt.show()

plt.figure(figsize=(8, 5))
agg_stats.loc['min'].plot(kind='bar', color=['teal','olive','maroon'])
plt.title("Min Score by Subject")
plt.ylabel("Min Marks")
plt.xlabel("Subject")
plt.xticks(rotation=0)
plt.grid(axis='y')
plt.show()

plt.figure(figsize=(10, 6))
plt.hist(df["average_score"], bins=15, color='slateblue', edgecolor='black')
plt.title("Distribution of Average Scores Across Students")
plt.xlabel("Average Score")
plt.ylabel("Number of Students")
plt.grid(axis='y')
plt.show()

top10 = df.nlargest(10, "total_score")
print("Top 10 students by total score:")
print(top10[["gender","math score","reading score","writing score","total_score","average_score"]])

plt.figure(figsize=(10, 6))
plt.barh(top10.index.astype(str), top10["total_score"], color='gold')
plt.title("Top 10 Students by Total Score")
plt.xlabel("Total Score")
plt.ylabel("Student Index")
plt.gca().invert_yaxis()
plt.show()
