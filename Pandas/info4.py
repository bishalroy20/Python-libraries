#4-----------info of any data-----------

import pandas as pd


data = {
    "Name" : ['Rudro' , 'Joyonto' ,'Dhrubo' , 'Alim'] ,
    "Age" : [25 , 23 , 22 ,25] ,
    'City' : ['Mymensing' , 'moulovibazer' , 'thakurgaon' , 'Dhamrai']

}


# df = pd.read_json("sample_Data.json")
df = pd.DataFrame(data) 
print('Displaying Data ')
print(df.info())

