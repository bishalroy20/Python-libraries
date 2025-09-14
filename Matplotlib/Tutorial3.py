# ==================plotting bar charts=====================

""" 
Bar charts : Category comparison Data Analysis .
Histograms : Numerical Distribution Data Insights .
Pie charts : Proportion Illustration whole representation .
 """

# syntex = plt.bar(x , height , color = 'color name' , width = value , label = 'label name')

import matplotlib.pyplot as plt 

product = ['Fan' , 'Switch' , 'Socket' , 'Wire']
sales = [1000 , 500 , 2500 , 800]

# plt.bar(product , sales , color='orange' , label ='sales 2025')
plt.barh(product , sales , color='orange' , label ='sales 2025')
plt.xlabel('Product')
plt.ylabel('Sales')

plt.title('Product sale comparison')

plt.legend(loc = 'upper left' , fontsize = 10)

plt.show()









