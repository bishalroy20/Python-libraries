""" interpolation is a technique by this we can set  estimate values

10 20 NaN 30 40 . in the NaN it will fill 30 in the seris automatic . it is call inter polation.

why use
-preserve data integrity
-smooth trends
-avoid data loss

interpolate() method is use for this

"""


import pandas as pd

data = {
    "time" : [1,2,5,8,9],
    "value" : [10 ,None ,30, None , 50]
}

df = pd.DataFrame(data)

#linear , polynomial , time

df['value'] = df['value'].interpolate(method="linear" )

print(df)
