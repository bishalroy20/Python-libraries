#5------------------describe method-----------------

import pandas as pd

""" step 1 : sample data frame 
why we need it
-To see the count
-mean 
-standard deviation
-min , max of data col
- 25% , 50% , 75% of each col

"""

data = {
    "name" : ['Sourab' , 'Das' , 'Mokbul' , 'Pinak' , 'sizen' ,'moin' ,'sayem' , 'robiul'],
    "Age" : [23,23,23,22,25,25,23,24],
    "Salary" : [5200,2500,2300,3200,5400,8500,9500,14000],
    "Performance score" : [89,87,85,88,78,98,78,88] 
}

df = pd.DataFrame(data)
print('The data is : ')
print(df)

print("Using Describe method : ")
print(df.describe())


