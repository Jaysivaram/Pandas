import pandas as pd
import numpy as np

data = {
    "EmpID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Name": ["Arun", "Bala", "Kumar", "Deepak", "Ravi", "Priya", "Suresh", "Divya"],
    "Age": [25, 30, 28, 35, 26, 29, 32, 27],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "IT", "Finance", "HR"],
    "Salary": [30000, 45000, 40000, 55000, 35000, 50000, 60000, 32000],
    "Experience": [2, 5, 3, 8, 2, 6, 9, 3]
}

df = pd.DataFrame(data)


print(f"First Five Employee List \n ${df.head(5)}")



print(f"Find the Avg Salary \n ${df['Salary'].mean()}" )

print(f"Find employees with more than 3 years of experience. ${df['Experience'] > 3}")

print(f"Find the highest salary in each department. ${df.groupby('Department')['Salary'].max()}")

df["AnnualSalary"] = df["Salary"] * 12

print(f"Create a new column AnnualSalary calculated using monthly Salary × 12. ${df['AnnualSalary']}")