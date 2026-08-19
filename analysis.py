import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student_performance.csv")

print("Dataset shape:", df.shape)
print("\nSummary:")
print(df.describe())

# Average score
average_score = df["final_score"].mean()
print(f"\nAverage final score: {average_score:.2f}")

# Top students
top_students = df.sort_values("final_score", ascending=False).head(5)
print("\nTop 5 students:")
print(top_students[["student_id", "final_score"]])

# Correlations
print("\nCorrelation with final score:")
print(df[["study_hours_per_week", "attendance_percent",
          "assignments_completed", "final_score"]].corr()["final_score"].sort_values(ascending=False))

# Visualization 1: study hours vs final score
plt.figure(figsize=(7, 5))
plt.scatter(df["study_hours_per_week"], df["final_score"])
plt.xlabel("Study Hours per Week")
plt.ylabel("Final Score")
plt.title("Study Hours vs Final Score")
plt.tight_layout()
plt.savefig("study_hours_vs_score.png")
plt.show()

# Visualization 2: attendance vs final score
plt.figure(figsize=(7, 5))
plt.scatter(df["attendance_percent"], df["final_score"])
plt.xlabel("Attendance (%)")
plt.ylabel("Final Score")
plt.title("Attendance vs Final Score")
plt.tight_layout()
plt.savefig("attendance_vs_score.png")
plt.show()

# Visualization 3: final score distribution
plt.figure(figsize=(7, 5))
plt.hist(df["final_score"], bins=5)
plt.xlabel("Final Score")
plt.ylabel("Number of Students")
plt.title("Final Score Distribution")
plt.tight_layout()
plt.savefig("final_score_distribution.png")
plt.show()
