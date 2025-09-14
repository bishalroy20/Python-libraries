#sorting data
""" 
data is unsorted so we need the data in filter rows
sort data in 1 column --> sort_values()

df.sort_values(by="cilumn name" , True/False , inplace=True)  asc-True , desc-False


 """

import pandas as pd

data = {
    "Name" : ['Arjun' , 'Ram' , 'Rahim' ,'Sen'],
    "Age" : [ 25 ,52 , 56 , 35] ,
    "Salary" : [58000 , 98000 , 100000 , 58000]

}

df = pd.DataFrame(data)

# df.sort_values(by='Salary', ascending=False, inplace=True)  # 1col sort
df.sort_values(by=['Salary' , 'Age'], ascending=[False , True], inplace=True)  # multiple col sort
# print(df)


""" aggregating data means sum , mean , avg of data . """


""" 
df['col name'].sum()
df['col name'].mean()
df['col name'].max()
df['col name'].min()
count()
std()
 """

avg_salary = df['Salary'].mean()
print(avg_salary)


