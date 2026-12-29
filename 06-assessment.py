import numpy as np
import pandas as pd

a = np.array([12, 45, 23, 67, 89, 34, 90, 15])


print(f"Extract values greater than 40 ${a[a > 40]}")

print(f"Extract values between than 20 to 70 ${a[(a >= 20) & (a<=70)]}")

print(f"count how many values are greater than 40 ${a[a > 40].size}")

print(f"Sort in ascending order ${np.sort(a)}")

print(f"Sort in scending order ${np.sort(a)[::-1]}")

print(f"Get the indices that would sort the original array ${np.argsort(a)}")

data = {
    "EmpID": [101, 102, 103, 104, 105],
    "Name": ["Arun", "Bala", "Kumar", "Priya", "Ravi"],
    "Salary": [30000, np.nan, 45000, np.nan, 50000],
    "Experience": [2, 5, np.nan, 4, 6],
    "Department": ["IT", "HR", "IT", "Finance", "HR"]
}

df = pd.DataFrame(data)


print(f"find missing values ${df.isnull()}")


df['Salary'] = df['Salary'].fillna(df['Salary'].mean())

print(f"Replace missing Salary values with the Salary mean ${df}")

df['Experience'] = df['Experience'].fillna(df['Experience'].median())
print(f"Replace missing Experience values with the Experience median. ${df}")

depcounts = df['Department'].value_counts()


print(f"Count employees in each department and Find the department with the highest number of employees. ${depcounts}, ${depcounts.max()}")

df1 = pd.DataFrame({"Name": ["Arun", "Bala"], "Salary": [30000, 45000]})
df2 = pd.DataFrame({"Name": ["Kumar", "Deepak"], "Salary": [40000, 55000]})

result = pd.concat([df1, df2], ignore_index=True)

print(result)

emp = pd.DataFrame({
    "EmpID":[101, 102, 103],
    "Name": ["Arun", "Bala", "Deepak"],
    "Department": ["IT", "HR", "Finance"]
})

salary_info = pd.DataFrame({
    "EmpID": [101, 102, 103],
    "Salary": [30000, 45000, 50000]
})


merged = pd.merge(emp,salary_info,on='EmpID',how='inner')

print(f"merge based on employee id ${merged}")