import numpy as np
import pandas as pd

data = {
    "Name": ["Arun", "Bala", "Kumar", "Deepak", "Ravi", "Priya"],
    "Age": [25, 30, 28, 35, 26, 29],
    "Salary": [30000, 45000, 40000, 55000, 35000, 50000],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "IT"],
    "Experience": [2, 5, 3, 8, 2, 6]
}

df = pd.DataFrame(data)


a1 = np.arange(24).reshape(2,3,4)

# print(f"shape ${a1.shape} dimention ${a1.ndim} number of elements ${a1.size}")


a2 = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

b2 = np.array([1, 2, 3])


print(f"Addition of numpy ${a2 + b2}")


print(f"Aggregation sum of all columns: ${np.sum(a2,axis = 0)} sum of all rows: ${np.sum(a2,axis = 1)} average of all elements: ${np.mean(a2)}")


print(f" Print employees who work in  IT and salary greater than 35k ${df[(df['Department'] == 'IT') & (df['Salary'] > 35000)]}")


print(f"Find Avg and max and total employee by department ${df.groupby('Department')['Salary'].agg(avg_salary = 'mean',max_salary = 'max', total_employees = 'count')}")