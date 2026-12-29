import pandas as pd
import numpy as np

data = {
    "EmpID": [101, 102, 103, 104, 105, 106, 107, 108, 108],
    "Name": ["Arun", "Bala", "Kumar", "Deepak", "Ravi", "Priya", None, "Divya", "Divya"],
    "Age": [25, 30, np.nan, 35, 26, 29, 32, 27, 27],
    "Department": ["IT", "HR", "IT", "Finance", None, "IT", "Finance", "HR", "HR"],
    "Salary": [30000, 45000, 40000, np.nan, 35000, 50000, 60000, 32000, 32000],
    "Experience": [2, 5, 3, 8, np.nan, 6, 9, 3, 3]
}

df = pd.DataFrame(data)


# print(f"Find missing values in every column \n ${df.isnull()}")

# print(f"Count missing values in every column \n ${df.isnull().sum()}")

# print(f"Remove duplicate employee records. \n ${df.drop_duplicates('Name')}")

# print(f"Replace missing Age with average Age \n ${df['Age'].fillna(df['Age'].mean())}")

# print(f"Replace missing Salary with average Salary. \n ${df['Salary'].fillna(df['Salary'].mean())}")

# print(f"Display employees whose Department is missing.. \n ${df[df['Department'].isnull()]}")


df['Experience'] = df['Experience'].fillna(df['Salary'].median())
print(f"Replace missing Experience values with the median Experience \n ${df}")

df['Name'] = df['Name'].fillna('Unknown')

print(f"Replace missing Name values with Unknown'. \n ${df}")

print(f"Remove duplicate records based on EmpID and store the result in a new DataFrame called clean_df. \n ${df.drop_duplicates('EmpID')}")

print(f"After cleaning, display the number of missing values remaining in each column. \n ${df.isnull().sum()}")