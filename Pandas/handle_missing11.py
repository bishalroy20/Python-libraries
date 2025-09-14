#dropna() method

#missing data isnull()
import pandas as pd
 
data = {
    "name" : ['Sourab' , 'Das' , 'Mokbul' , 'Pinak' , 'sizen' ,'moin' ,'sayem' , 'robiul'],
    "Age" : [23,26,23,22,25,25,23,24],
    "Salary" : [5200,None,2300,3200,5400,8500,9500,14000],
    "Performance score" : [89,None,85,88,78,98,78,88] 
}

df = pd.DataFrame(data)
# df.dropna(axis=0 , inplace = True)  #row , 0
# df.dropna(axis=1 , inplace = True)   #column , 1
 
# df.fillna( 0, inplace=True)

# jodi default value 0 na diye calculate kono value dite chai tahole 
df['Salary'].fillna(df['Salary'].mean() , inplace=True)
df['Performance score'].fillna(df['Performance score'].mean() , inplace=True)
print(df)
