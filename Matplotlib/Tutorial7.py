# --------subplots and layout adjustments------------


""" line chart and bar chart in one page . 

1. space save
2. multiple chart in one page

"""

# plt.subplot(nrows , ncols , index)

import matplotlib.pyplot as plt 
x = [1,2,3,4]
y = [20 ,30,62,74]

# plt.subplot(1,2,1)  #1st row 2nd column 1st subplot
# plt.plot(x,y)



a = [1,2,3,4]
# b = [50 ,30,62,74]
# plt.subplot(1,2,2)  #1st row 2nd column 1st subplot
# plt.bar(a,b)
# plt.show()


 

# fig , ax = plt.subplots(nrows , ncols , figsize = (width , height))
fig, ax = plt.subplots(1,2 , figsize = (10 , 5))
fig.suptitle('comparison line and bar charts .')
ax[0].plot(x,y , color='black')
ax[0].set_title('Line plot')

ax[1].bar(x, y , color='green')
ax[1].set_title('Bar chart')

plt.tight_layout()  #automatic tight to screen 
plt.show()