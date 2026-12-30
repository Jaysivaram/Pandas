import numpy as np
import pandas as pd

############################## Step 1 — Create the dataset

data = {
    "EmpID": [101, 102, 103, 104, 105, 106, 107, 108, 108],
    "Name": ["Arun", "Bala", "Kumar", "Deepak", "Ravi", "Priya", "Manoj", "Divya", "Divya"],
    "Age": [25, 30, np.nan, 35, 28, 29, 32, 27, 27],
    "Salary": [30000, 45000, 40000, np.nan, 35000, 50000, 55000, 48000, 48000],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "IT", "Finance", "IT", "IT"],
    "Experience": [2, 5, 3, 8, np.nan, 6, 9, 4, 4],
    "Performance": [78, 85, 90, 72, 88, 95, 80, 91, 91]
}

df = pd.DataFrame(data)

# print(df)


# Step 2 — Data cleaning


print(f"Find the number of rows and columns. ${df.shape}")

print(f"Identify all missing values. ${df.isnull()}")

print(f"Find duplicate records. ${df.duplicated()}")

df = df.drop_duplicates()

print(f"Remove duplicate records based on EmpID. ${df}")

df['Age'] = df['Age'].fillna(df['Age'].mean())
print(f"Fill missing Age with the age mean. ${df}")

df['Salary'] = df['Salary'].fillna(df['Salary'].median())
print(f"Fill missing Salary with the salary median.. ${df}")

df['Experience'] = df['Experience'].fillna(df['Experience'].median())
print(f"Fill missing Experience with the experience median... ${df}")

print(f"Verify there is no na and duplicate value : missing values: ${df.isnull().sum()}, Duplicate Values ${df.duplicated().sum()}")


############################ Step 3 — Data analysis

print(f"Find the average salary. ${df['Salary'].mean()}")

print(f"Find the highest and lowest salary..${df.sort_values('Salary',ascending=False)}")

print(f"Find the average salary by department..${df.groupby('Department')['Salary'].mean()}")

print(f"Find the employee with the highest salary.${df.loc[df['Salary'].idxmax()]}")

print(f"Find employees whose performance is greater than 85.${df[df['Performance'] > 85]}")

print(f"Find employees who have more than 5 years of experience..${df[df['Experience'] > 5]}")

print(f"Find the department with the highest average salary. ${df.groupby('Department')['Salary'].mean().max()}")



##############################  Step 4 — NumPy integration


print(f"Calculate the average performance using NumPy. ${np.mean(df['Performance'].to_numpy())} ")

print(f"Find the highest performance. ${np.max(df['Performance'].to_numpy())}")

df['Salary'] = df['Salary'].to_numpy() * 1.10

print(f"Increase everyone's salary by 10%. ${df}")

npperfomance = df['Performance'].to_numpy()

print(f"Find employees whose performance is greater than 85 using NumPy Boolean filtering.${npperfomance[npperfomance > 85]}")

print(f"Calculate the salary difference between the highest-paid and lowest-paid employees.${df['Salary'].to_numpy().max()-df['Salary'].to_numpy().min()}")




########################### Step 5 — Business insights


# Finance

# priya

# 4

# where is the company there is no company details

#i will create appraisal matrics by this dataset