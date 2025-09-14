""" merging : two or more dataframe combine together .
 """
import pandas as pd

df_customer = pd.DataFrame({
    'customerId' : [1,2,5],
    'Name' : ['animesh' , 'sukesh' , 'pardesh'],

})

# order dataframe
df_orders = pd.DataFrame({
    'customerId' : [1,2,4],
    'OrderAmount' : [250,360,480]
})

df_merged = pd.merge(df_customer , df_orders , on='customerId' , how='inner')

print(df_merged)

# how --> inner(gives only those which is not missing) , outer(all and fill NaN) , left(keep left and right is missing fill NaN) , right(keep right and fill missing value NaN) .
# cross join --> gives a cartesian . when we need combination we use it . m row , n row -> m*n .



