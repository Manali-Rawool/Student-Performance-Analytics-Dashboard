
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("data/student_performance.csv")

# Calculate total and average marks
df["Total_Marks"] = (
    df["Math_Marks"]
    + df["Science_Marks"]
    + df["English_Marks"]
)

df["Average_Marks"] = (df["Total_Marks"] / 3).round(2)

# Assign result
df["Result"] = np.where(
    df["Average_Marks"] >= 40,
    "Pass",
    "Fail"
)

# Dataset overview
print("\n===== STUDENT PERFORMANCE ANALYSIS =====")

print("\n1. Dataset Information")
print("Total Students:", len(df))
print("Total Columns:", len(df.columns))

print("\n2. Average Subject Marks")
print(df[["Math_Marks", "Science_Marks", "English_Marks"]].mean())

print("\n3. Overall Performance")
print("Average Marks:", round(df["Average_Marks"].mean(), 2))
print("Average Attendance:", round(df["Attendance"].mean(), 2))

print("\n4. Result Analysis")
print(df["Result"].value_counts())

print("\n5. Top 5 Performers")
print(
    df.nlargest(5, "Average_Marks")[
        ["Student_Name", "Average_Marks", "Attendance"]
    ]
)

print("\n6. Attendance vs Average Marks")
print(
    df.groupby("Result")["Attendance"].mean().round(2)
)

# Save analyzed dataset
df.to_csv("data/student_performance_analyzed.csv", index=False)

print("\nAnalysis completed successfully!")
print("Analyzed dataset saved!")
