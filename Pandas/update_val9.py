#update
import pandas as pd


data = {
    "name" : ['Sourab' , 'Das' , 'Mokbul' , 'Pinak' , 'sizen' ,'moin' ,'sayem' , 'robiul'],
    "Age" : [23,23,23,22,25,25,23,24],
    "Salary" : [5200,2500,2300,3200,5400,8500,9500,14000],
    "Performance score" : [89,87,85,88,78,98,78,88] 
}

# df = pd.read_json("sample_Data.json")
df = pd.DataFrame(data)

#.loc[]  --> df.loc[row_index , "column name" ] = new_value

df.loc[1 , "Performance score"] = 90  #87 -> 90


# increasing salary by 5%
df['Salary'] = df['Salary'] * 1.05


# print(df)

#-------------------drop -----------------------


#df.drop(columns = ["columnName"] , inplace = True)
# df.drop(columns= ["Performance score"] , inplace=True)

#for multilple 
df.drop(columns=["Performance score" , "Age"] , inplace = True)
print(df)