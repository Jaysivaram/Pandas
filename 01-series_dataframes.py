import pandas as pd


a = pd.Series([80, 90, 75, 85])

data = {
    "Name": ["Arun", "Bala", "Kumar", "Deepak", "Ravi"],
    "Age": [25, 30, 28, 35, 26],
    "Salary": [30000, 45000, 40000, 55000, 35000],
    "Department": ["IT", "HR", "IT", None, "HR"]
}

b = pd.DataFrame(data)

# print(b['Marks'])


# print(b.shape)
# print(b.head(3))
# print(b.tail)
# print(b.columns)
# print(b.info())
# print(b.describe(include="all"))

# print(b[["Name","Department"]])

# print(b["Name"])


# print(b.loc[0:2])

# print(b.iloc[0:3])

# print(b[b["Salary"] > 40000])


# print(b[b["Department"] == "IT"])


# print(b[b["Age"] > 30])

# print(b[(b["Age"] >= 25) & (b["Salary"] > 35000)])

b.loc[1,"Salary"] = None
# print(b.head)


# print(b.isnull())


# print(b["Salary"].isnull().sum())

# print(b.dropna())

# print(b.fillna(0))

# print(b.groupby("Department",dropna=False)["Salary"].mean())



# print(b.sort_values("Salary",ascending=False))

# print(b.sort_values(["Department","Salary"],ascending=[False,True]))

employees = pd.DataFrame({
    "EmpID": [1, 2, 3],
    "Name": ["Arun", "Bala", "Kumar"]
})

salaries = pd.DataFrame({
    "EmpID": [1, 2, 4],
    "Salary": [30000, 40000, 50000]
})

result = pd.merge(
    employees,
    salaries,
    on="EmpID",
    how="right"
)

df1 = pd.DataFrame({
    "Name": ["Arun", "Bala"],
    "Age": [25, 30]
})

df2 = pd.DataFrame({
    "Name": ["Kumar", "Ravi"],
    "Age": [28, 26]
})

result = pd.concat([df1, df2], axis=1)

print(result)

# print(result)




