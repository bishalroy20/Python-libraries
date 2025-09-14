#8 add column to data

import pandas as pd


data = {
    "name" : ['Sourab' , 'Das' , 'Mokbul' , 'Pinak' , 'sizen' ,'moin' ,'sayem' , 'robiul'],
    "Age" : [23,23,23,22,25,25,23,24],
    "Salary" : [5200,2500,2300,3200,5400,8500,9500,14000],
    "Performance score" : [89,87,85,88,78,98,78,88] 
}

# df = pd.read_json("sample_Data.json")
df = pd.DataFrame(data) 

df['Bonus'] = df['Salary'] * .1
# print(df)


#using insert()

#df.insert(location index(integer value) , "column name" , some data)

df.insert(0 , 'Employee_id' , [1,2,3,4,5,6,7,8])
print(df)