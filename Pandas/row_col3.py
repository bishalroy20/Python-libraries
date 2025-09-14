# 3

import pandas as pd

# head(n) if n is not given default is 5 
# tail(n)  if n is not given default is 5 
 

df = pd.read_json("sample_Data.json")

print("Display first 10 rows")
print(df.head(10)) #value must be in integer


print("Display last 10 rows")
# print(df.tail(10))

print(df.tail())   # by default 5