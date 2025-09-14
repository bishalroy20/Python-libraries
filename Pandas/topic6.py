#6  ------------shape and columns

import pandas as pd

data = {
    "name" : ['Sourab' , 'Das' , 'Mokbul' , 'Pinak' , 'sizen' ,'moin' ,'sayem' , 'robiul'],
    "Age" : [23,23,23,22,25,25,23,24],
    "Salary" : [5200,2500,2300,3200,5400,8500,9500,14000],
    "Performance score" : [89,87,85,88,78,98,78,88] 
}

df = pd.DataFrame(data)

print(f'shape : {df.shape}') #(col , row)
print(f'Columns : {df.columns}') #give the column title name


