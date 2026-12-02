import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ===============================
# 1. NUMPY OPERATORS
# ================================
row1 = [85, 90, 88]
row2 = [70, 75, 72]
row3 = [92, 88, 95]
row4 = [65, 70, 68]
marks = np.array([row1, row2, row3, row4])

print("Shape:", marks.shape)
student_averages = np.round(marks.mean(axis=1), 2)
subject_averages = np.round(marks.mean(axis=0), 2)
print(f"Student averages: {student_averages.tolist()}")
print(f"Subject averages: {subject_averages.tolist()}")

# Add 5 grace marks by broadcasting 
marks_grace = marks + 5
print("Marks with +5 grace:\n", marks_grace)

# Weighted scores with np.dot
weights = np.array([0.3, 0.3, 0.4])
weighted_scores = np.dot(marks, weights)
print("Weighted scores:", np.round(weighted_scores, 2).tolist())
print("-" * 50)

# ========================================
# 2. PANDAS INSPECTION & FILTERING
# =====================
df = pd.read_csv("employees.csv")
df["salary"] = pd.to_numeric(df["salary"])
print("--- DataFrame Info ---")
df.info()
print("\n--- DataFrame Describe ---")
print(df.describe())

# Using loc, iloc, and filtering
print("\nFirst row via iloc:\n", df.iloc[0])
print("\nNames & Salaries via loc:\n", df.loc[0:2, ["name", "salary"]])
it_high_earners = df[(df["department"] == "IT") & (df["salary"] > 60000)]
print("\nFiltered IT > 60000:\n", it_high_earners)
print("-" * 50)

#======================================
# 3. DATA CLEANIG 
#=======================================
df_dirty = df.copy()
# Introduce 2 missing salaries
df_dirty.loc[1, "salary"] = np.nan
df_dirty.loc[5, "salary"] = np.nan
# Add 1 duplicate row
df_dirty = pd.concat([df_dirty, df_dirty.iloc[[0]]], ignore_index=True)

# Clean: deop duplicates, convert salary to numeric
df_clean = df_dirty.drop_duplicates().copy()
df_clean["salary"] = pd.to_numeric(df_clean["salary"], errors="coerce")
median_salary = df_clean["salary"].median()
df_clean["salary"] = df_clean["salary"].fillna(median_salary).astype(int)

print("Cleaned DataFrame rows:", len(df_clean))
print("-" * 50)

# =====================================
# 4. ROUPBY & MERGE
# ===============================
#  Groupby on clean original dataset
dept_stats = df.groupby("department")["salary"].agg(
    headcount="count",
    avg_salary="mean",
    max_salary="max"
).reset_index()

hc_summary = " | ".join(
    f"{row['department']} {int(row['headcount'])}" for _, row in dept_stats.iterrows()
)
print(f"Headcount: {hc_summary}")

# Load depatment.csv and perform
departments = pd.read_csv("departments.csv")

inner_join = pd.merge(df, departments, on="department", how="inner")
left_join = pd.merge(df, departments, on="department", how="left")
outer_join = pd.merge(df, departments, on="department", how="outer")

# Identify department(s) with no employees listed
no_emp_depts = outer_join[outer_join["id"].isna()]["department"].tolist()
print(f"Outer join: department with no employee listed -> {', '.join(no_emp_depts)}")
print("-" * 50)

# ====================================================
# 5. MATPLOTLIB: 4 CHARTS SAVED AS PNG
# ====================================================
# Chart 1: Bar chart - Average Salary by Department
plt.figure(figsize=(8, 5))
plt.bar(dept_stats["department"], dept_stats["avg_salary"], color=["#4C72B0", "#55A868", "#C44E52", "#8172B3"], label="Avg Salary")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary (INR)")
plt.legend()
plt.tight_layout()
plt.savefig("chart1_bar_avg_salary.png")
plt.close()
print("Chart 1 Insight: Finance has the highest average salary (90,000), while Sales has the lowes (41,000).")

# Chart 2: Histogram - Salary Distribution
plt.figure(figsize=(8, 5))
plt.hist(df["salary"], bins=5, color="#55A868", edgecolor="black", label="Employee Count")
plt.title("Employee Salary Distribution")
plt.xlabel("Salary (INR)")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()
plt.savefig("chart2_histogram_salary.png")
plt.close()
print("Chart 2 Insight: Most employees earn between 45,000 and 75,000, with one high outlier at 90,000.")


# Chart 3: Scatter Plot - Employee ID vs Salary
plt.figure(figsize=(8, 5))
plt.scatter(df["id"], df["salary"], color="#C44E52", s=80, label="Employee Salary")
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary (INR)")
plt.legend()
plt.tight_layout()
plt.savefig("chart3_scatter_id_salary.png")
plt.close()
print("Chart 3 Insight: Salary peak around mid-list IDs (IDs 4 and 5) rather than increasing linearly with ID. ")

# Chart 4: Line Chart -Student Average Marks Trend
students = ["Student 1", "Student 2", "Student 3", "Student 4"]
plt.figure(figsize=(8, 5))
plt.plot(students, student_averages, marker="o", linestyle="-", color="#8172B3", label="Average Marks")
plt.title("Student Average Marks Across Subjects")
plt.xlabel("Student")
plt.ylabel("Average Marks")
plt.legend()
plt.tight_layout()
plt.savefig("chart4_line_student_marks.png")
plt.close()
print("Chart 4 Insight: Student 3 achieved the highest average score (91.67), while Student 4 scored the lowest (67.67).")


