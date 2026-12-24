
# IMPORT LIBRARIES
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# CREATE DATAFRAME
students = pd.DataFrame({
    "Student_ID": [101, 102, 103, 104, 105, 106,
                   107, 108, 109, 110, 111, 112],

    "Name": ["Ada", "John", "Mary", "Peter", "Grace", "David",
             "Esther", "Samuel", "Ruth", "Daniel", "Faith", "Michael"],

    "Department": ["Sociology", "Computer Science", "Economics",
                   "Sociology", "Computer Science", "Economics",
                   "Sociology", "Computer Science", "Economics",
                   "Sociology", "Computer Science", "Economics"],

    "Semester": ["First", "First", "First", "Second", "Second",
                 "Second", "First", "First", "Second", "Second",
                 "Second", "First"],

    "Study_Hours": [5, 8, 4, 6, 9, 3, 7, 5, 6, 2, 7, 4],

    "Exam_Score": [75, 88, 65, 80, 92, 55, 85, 72, 78, 45, 84, 68],

    "Attendance": [90, 95, 80, 85, 98, 70, 92, 88, 85, 60,
                   np.nan, np.nan]
})

# DISPLAY THE FIRST FIVE ROWS
print("\nFIRST FIVE ROWS")
print(students.head())

# CHECK DATAFRAME INFORMATION
print("\nDATAFRAME INFORMATION")
students.info()

# FIND NUMBER OF ROWS AND COLUMNS
print("\nDATAFRAME SHAPE")
print(students.shape)

# DISPLAY COLUMN NAMES
print("\nCOLUMN NAMES")
print(students.columns)

# GENERATE DESCRIPTIVE STATISTICS
print("\nDESCRIPTIVE STATISTICS")
print(students.describe())

# SELECT NAME AND EXAM SCORE COLUMNS
print("\nSTUDENT NAMES AND EXAM SCORES")
print(students[["Name", "Exam_Score"]])

# FILTER STUDENTS WHOSE EXAM SCORES ARE ABOVE 75
print("\nSTUDENTS WITH EXAM SCORES ABOVE 75")
print(students[students["Exam_Score"] > 75])

# FIND STUDENTS WHOSE STUDY HOURS ARE BELOW 5
print("\nSTUDENTS WITH STUDY HOURS BELOW 5")
print(students[students["Study_Hours"] < 5])

# SORT STUDENTS BY EXAM SCORE FROM HIGHEST TO LOWEST
print("\nSTUDENTS SORTED BY EXAM SCORE")
print(students.sort_values(
    by="Exam_Score",
    ascending=False
))

# CREATE PERFORMANCE COLUMN
students["Performance"] = np.where(
    students["Exam_Score"] >= 75,
    "Pass",
    "Needs Improvement"
)

print("\nSTUDENT PERFORMANCE")
print(students[["Name", "Exam_Score", "Performance"]])

# CALCULATE AVERAGE EXAM SCORE
print("\nAVERAGE EXAM SCORE")
print(students["Exam_Score"].mean())

# FIND HIGHEST AND LOWEST EXAM SCORES
print("\nHIGHEST EXAM SCORE")
print(students["Exam_Score"].max())

print("\nLOWEST EXAM SCORE")
print(students["Exam_Score"].min())

# CALCULATE AVERAGE STUDY HOURS
print("\nAVERAGE STUDY HOURS")
print(students["Study_Hours"].mean())

# CALCULATE MULTIPLE STATISTICS
print("\nEXAM SCORE STATISTICS")
print(students["Exam_Score"].agg(
    ["mean", "median", "max", "min"]
))

# COUNT STUDENTS IN EACH DEPARTMENT
print("\nSTUDENTS PER DEPARTMENT")
print(students["Department"].value_counts())

# FIND UNIQUE DEPARTMENTS
print("\nUNIQUE DEPARTMENTS")
print(students["Department"].unique())

# COUNT NUMBER OF UNIQUE DEPARTMENTS
print("\nNUMBER OF UNIQUE DEPARTMENTS")
print(students["Department"].nunique())

# GROUP STUDENTS BY DEPARTMENT AND CALCULATE AVERAGE EXAM SCORE
print("\nAVERAGE EXAM SCORE BY DEPARTMENT")
print(students.groupby("Department")["Exam_Score"].mean())

# CREATE PIVOT TABLE
print("\nAVERAGE EXAM SCORES BY DEPARTMENT AND SEMESTER")
print(students.pivot_table(
    values="Exam_Score",
    index="Department",
    columns="Semester",
    aggfunc="mean"
))

# SET STUDENT_ID AS THE DATAFRAME INDEX
students = students.set_index("Student_ID")

# SELECT A PARTICULAR STUDENT USING .LOC
print("\nSTUDENT WITH ID 102")
print(students.loc[102])

# SELECT PARTICULAR ROWS AND COLUMNS USING .LOC
print("\nSELECTED STUDENTS AND COLUMNS")
print(students.loc[[101, 103], ["Name", "Department"]])

# SORT DATAFRAME BY INDEX
print("\nDATAFRAME SORTED BY INDEX")
print(students.sort_index(ascending=False))

# SLICE ROWS USING .LOC
print("\nSTUDENT IDS 101 TO 105")
print(students.loc[101:105])

# SELECT ROWS USING .ILOC
print("\nSELECTED ROW POSITIONS")
print(students.iloc[[0, 2, 3, 5, 6]])

# CREATE MULTIINDEX USING DEPARTMENT AND SEMESTER
students_multi = students.reset_index().set_index(
    ["Department", "Semester"]
)

print("\nMULTIINDEX DATAFRAME")
print(students_multi)

# RETRIEVE INFORMATION FROM MULTIINDEX DATAFRAME
print("\nSOCIOLOGY STUDENTS IN FIRST SEMESTER")
print(students_multi.loc[("Sociology", "First")])


# HISTOGRAM OF EXAM SCORES
plt.figure(figsize=(8, 5))

students["Exam_Score"].hist()

plt.title("Distribution of Students' Exam Scores")
plt.xlabel("Exam Scores")
plt.ylabel("Number of Students")
plt.tight_layout()

plt.savefig("visualisations/exam_score_histogram.png", dpi=300, bbox_inches="tight")
plt.show()

# BAR CHART OF STUDENTS IN EACH DEPARTMENT
plt.figure(figsize=(8, 5))

students["Department"].value_counts().plot(kind="bar")

plt.title("Number of Students per Department")
plt.xlabel("Department")
plt.ylabel("Number of Students")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("visualisations/students_per_department.png", dpi=300, bbox_inches="tight")
plt.show()

# LINE PLOT OF EXAM SCORES
plt.figure(figsize=(8, 5))

students["Exam_Score"].plot(kind="line", marker="o")

plt.title("Students' Exam Scores")
plt.xlabel("Student ID")
plt.ylabel("Exam Score")
plt.tight_layout()

plt.savefig("visualisations/students_exam_scores.png", dpi=300, bbox_inches="tight")
plt.show()

# SCATTER PLOT OF STUDY HOURS AGAINST EXAM SCORES
plt.figure(figsize=(8, 5))

students.plot(
    kind="scatter",
    x="Study_Hours",
    y="Exam_Score"
)

plt.title("Study Hours vs Exam Scores")
plt.xlabel("Study Hours")
plt.ylabel("Exam Scores")
plt.tight_layout()

plt.savefig("visualisations/study_hours_vs_exam_scores.png", dpi=300, bbox_inches="tight")
plt.show()

# LAYER TWO HISTOGRAMS WITH TRANSPARENCY AND LEGEND
plt.figure(figsize=(8, 5))

pass_scores = students.loc[
    students["Performance"] == "Pass", "Exam_Score"
]

improvement_scores = students.loc[
    students["Performance"] == "Needs Improvement", "Exam_Score"
]

plt.hist(pass_scores, alpha=0.5, label="Pass")
plt.hist(improvement_scores, alpha=0.5, label="Needs Improvement")

plt.title("Exam Score Distribution by Performance")
plt.xlabel("Exam Scores")
plt.ylabel("Number of Students")
plt.legend()
plt.tight_layout()

plt.savefig("visualisations/exam_scores_by_performance.png", dpi=300, bbox_inches="tight")
plt.show()

# IDENTIFY MISSING VALUES
print("\nMISSING VALUES")
print(students.isna())

# COUNT MISSING VALUES IN EACH COLUMN
print("\nNUMBER OF MISSING VALUES")
print(students.isna().sum())

# FILL MISSING ATTENDANCE VALUES WITH THE AVERAGE
students["Attendance"] = students["Attendance"].fillna(
    students["Attendance"].mean()
)

print("\nATTENDANCE AFTER FILLING MISSING VALUES")
print(students["Attendance"])

# SAVE DATAFRAME AS CSV
students.reset_index().to_csv(
    "students.csv",
    index=False
)

print("\nDATAFRAME SAVED SUCCESSFULLY")

# READ CSV FILE
students_loaded = pd.read_csv("students.csv")

print("\nLOADED CSV DATA")
print(students_loaded.head())

print("\nPROJECT COMPLETED SUCCESSFULLY!")
