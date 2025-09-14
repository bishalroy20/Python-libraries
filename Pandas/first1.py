# 1
import pandas as pd

# print(pd.__version__)

# 1 .-------------How to read csv , json and excel files ------------------

# df = pd.read_json("sample_Data.json" ) 
df = pd.read_csv("sales_data_sample.csv" , encoding = "latin1")
# df = pd.read_excel("SampleSuperstore.xlsx" , engine='openpyxl')    #need to install xlrd and more libraries


print(df)
