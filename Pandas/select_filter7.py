#7-------------search and filter


import pandas as pd

data = {
    "name" : ['Sourab' , 'Das' , 'Mokbul' , 'Pinak' , 'sizen' ,'moin' ,'sayem' , 'robiul'],
    "Age" : [23,23,23,22,25,25,23,24],
    "Salary" : [5200,2500,2300,3200,5400,8500,9500,14000],
    "Performance score" : [89,87,85,88,78,98,78,88] 
}

df = pd.DataFrame(data)
# print(df)
# print('single column return')
# print(df['name'])  
# print('Multiple column return')

# print(df[["name", "Age", "Salary"]])


# condition on row ------------#
# print('salary upto 5000 : ')
high_salary = df[df["Salary"] > 5000 ]
# print(high_salary) 


two_condition = df[(df['Salary'] > 8000) & (df['Age'] > 23)]
# print(two_condition)

two_condition2 = df[(df['Salary'] > 8000) | (df['Age'] > 23)]
# print(two_condition2)

