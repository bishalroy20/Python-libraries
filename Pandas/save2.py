# 2.-----------------------save data in csv , json and xlsx -----------------

import pandas as pd

data = {
    "Name" : ['Rudro' , 'Joyonto' ,'Dhrubo' , 'Alim'] ,
    "Age" : [25 , 23 , 22 ,25] ,
    'City' : ['Mymensing' , 'moulovibazer' , 'thakurgaon' , 'Dhamrai']

}

df = pd.DataFrame(data)
print(df)


# df.to_csv("Csv_data.csv" , index=False)
# df.to_excel("Csv_data.xlsx" , index=False)

df.to_json("Cse_data.json" , index=False)