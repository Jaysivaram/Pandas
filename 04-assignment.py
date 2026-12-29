import pandas as pd
import numpy as np

data = {
    "Name": ["Arun", "Bala", "Kumar", "Deepak", "Ravi"],
    "Salary": [30000, 45000, 40000, 55000, 35000],
    "Experience": [2, 5, 3, 8, 2],
    "Performance": [75, 90, 85, 60, 95]
}

df = pd.DataFrame(data)



salary = df["Salary"].to_numpy()
perfomace = df["Performance"].to_numpy()
print(f"Convert the Salary column into a NumPy array. ${salary}")

salary = salary * 1.10

print(f"Using NumPy, calculate a 10% salary increase for every employee. ${salary}")

print(f" avg,minimum and maximum perfomace avg: ${np.mean(perfomace)}, max ${np.max(perfomace)}, min ${np.min(perfomace)}")


df['IncreasedSalary'] = salary

print(f"dataframe with increasedSalary \n ${df}")

numpyData = df.to_numpy()

topEmployes = numpyData[numpyData[:,3] > 85]


print(f"Top employees list ${topEmployes}")