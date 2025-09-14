""" concatenation

vertically - row wise
horiontaly - column wise

pd.concate([df1 , df2] , axis=0 , ignore_index = True) 

axis = 0 rowwise , 1 col wise
ig_in true == index reset 
"""

import pandas as pd

region1 = pd.DataFrame({
    'customerId' : [1,2],
    'Name' : ['animesh' , 'sukesh' ],

})

# order dataframe
region2 = pd.DataFrame({
    'customerId' : [3,4],
    "Name" : ['Raju' , 'Sham']
})

# df_concat =  pd.concat([region1 , region2] , axis=0 , ignore_index=True)
# print(df_concat)
df_concat =  pd.concat([region1 , region2] , axis=1 , ignore_index=True)
print(df_concat)