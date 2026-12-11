import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load employee dataset
df = pd.read_csv("data/employees.csv")

# Display basic information
print("Employee Dataset")
print(df)

print("\nDataset Information:")
print(df.info())

# Department headcount
print("\nDepartment Headcount:")
print(df.groupby("department")["name"].count())

# Average salary
print("\nAverage Salary:")
print(df["salary"].mean())

# Highest salary
print("\nHighest Paid Employee:")
print(df.loc[df["salary"].idxmax()])

# Employees from Chennai
print("\nChennai Employees:")
print(df[df["city"] == "Chennai"]["name"].tolist())

# NumPy salary analysis
salaries = np.array(df["salary"])

print("\nSalary Statistics:")
print("Mean:", np.mean(salaries))
print("Maximum:", np.max(salaries))
print("Minimum:", np.min(salaries))

# Department chart
department_count = df.groupby("department")["name"].count()

plt.figure(figsize=(8, 5))
department_count.plot(kind="bar", label="Employees")

plt.title("Employee Headcount by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.legend()
plt.tight_layout()
plt.savefig("reports/department_headcount.png")
plt.show()

print("\nAnalysis completed successfully.")