# Grouping in pandas -apple , -banana , -mango

""" basic grouping

 """


import pandas as pd

data = {
    "Name" : ['Arjun' , 'Ram' , 'Rahim' ,'Sen' , 'karan' , 'tanun'],
    "Age" : [ 25 ,52 , 56 , 35 , 25 , 56] ,
    "Salary" : [58000 , 98000 , 100000 , 58000 , 25000 , 65000]

}


df = pd.DataFrame(data)
 
# ans = df.groupby('Age')['Salary'].mean()  #1 column
ans = df.groupby(['Name' , 'Age'])['Salary'].sum()  #multiple column

print(ans)