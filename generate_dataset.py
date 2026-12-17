
import pandas as pd
import numpy as np

# Reproducible sample dataset
np.random.seed(42)

total_students = 500

first_names = [
    "Aarav", "Ananya", "Rohan", "Siya", "Aditya",
    "Isha", "Vivaan", "Diya", "Arjun", "Meera",
    "Rahul", "Priya", "Karan", "Sneha", "Om",
    "Neha", "Atharva", "Riya", "Kabir", "Aditi"
]

last_names = [
    "Sharma", "Patil", "Verma", "Deshmukh", "Joshi",
    "Kulkarni", "Gupta", "More", "Singh", "Pawar"
]

students = []

for i in range(total_students):
    attendance = np.random.randint(50, 101)
    study_hours = np.random.randint(1, 9)

    # Generate marks influenced by attendance and study hours
    performance = (
        25
        + (attendance * 0.25)
        + (study_hours * 4)
        + np.random.normal(0, 8)
    )

    math_marks = int(np.clip(performance + np.random.normal(0, 7), 0, 100))
    science_marks = int(np.clip(performance + np.random.normal(0, 7), 0, 100))
    english_marks = int(np.clip(performance + np.random.normal(0, 7), 0, 100))

    gender = np.random.choice(["Male", "Female"])

    full_name = (
        np.random.choice(first_names)
        + " "
        + np.random.choice(last_names)
    )

    students.append({
        "Student_ID": f"STU{i+1:03d}",
        "Student_Name": full_name,
        "Gender": gender,
        "Attendance": attendance,
        "Study_Hours": study_hours,
        "Math_Marks": math_marks,
        "Science_Marks": science_marks,
        "English_Marks": english_marks
    })

# Create DataFrame
df = pd.DataFrame(students)

# Save dataset
df.to_csv("data/student_performance.csv", index=False)

print("Dataset generated successfully!")
print("Total Students:", len(df))
print("\nFirst 5 Records:")
print(df.head())
print("\nDataset Shape:", df.shape)
