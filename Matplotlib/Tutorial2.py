import matplotlib.pyplot as plt

# plt.plot(x , y , color='color name' , linestyle = 'line_style' , linewidth = value , marker = 'marker symbol' , label='labelname')


months = [1,2,3,4]
sales = [20000,5000,10000,22000]

plt.plot(months , sales , color='blue' , linestyle = '--' , linewidth=2 , marker='o' , label='2025 sales data')

plt.title('Monthly sales data ')
plt.xlabel('Months')
plt.ylabel('Sales per month')

# plt.legend()
# plt.legend(upper left = top left corner , lower left = bottom right corner  , font-size)

plt.legend(loc = 'upper left' , fontsize=13)

plt.grid( color = 'gray' , linestyle = ':' ,linewidth=1)

# plt.xlim(1,3)
# plt.ylim(0 , 25000)


plt.xticks((1,2,3,4) , ['january' , 'february' ,'march' , 'april' ])
plt.show()

