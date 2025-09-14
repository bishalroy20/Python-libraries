#missing data isnull()
import pandas as pd
 
data = {
    "name" : ['Sourab' , None , 'Mokbul' , 'Pinak' , 'sizen' ,'moin' ,'sayem' , 'robiul'],
    "Age" : [23,None,23,22,25,25,23,24],
    "Salary" : [5200,None,2300,3200,5400,8500,9500,14000],
    "Performance score" : [89,22,85,88,78,98,78,88] 
}


# df = pd.read_json("sample_Data.json")
df = pd.DataFrame(data)

# print(df)
print(df.isnull())
print(df.isnull().sum())   #how much value is missing