import numpy as np

num = np.array([75, 82, 90, 65, 88])

print(np.average(num))  
print(np.max(num))
print(np.min(num))
print(num)
print(num+5)

import pandas as pd

data = {
    "Name": ["asha", "Rahul", "Sara","John","Meera"],
    "Marks": [85, 42, 92,35,76],
    "City": ["Hyderabad", "Chennai", "Hyderabad","Mumbai","Chennai"]
}

df = pd.DataFrame(data)

print(df)
print("    Name and Marks:")
print(df[['Name', 'Marks']])
print(df['Marks'] > 70,)
print(df['Marks'].mean())

a = int(input("enter numerator"))
b = int(input("enter denominator"))

#