# --------- pie charts------------

import matplotlib.pyplot as plt

# plt.pie(values , labels=label_list , colors = color_list , autopct= '%1.1f%%')

# here %1.1%% means == 1 digit before 1.1 and %% means one % after 1.1 .

# 5 to 6 max .

region = ['North' , 'south' , 'east' , 'west']
revenue = [30000 , 25000 , 56000 , 33000]

plt.pie(revenue , labels = region , autopct = '%1.1f%%' , colors =['orange' , 'red' , 'green' , 'yellow'])

plt.show()