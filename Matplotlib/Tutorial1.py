import matplotlib.pyplot as plt

# matplotlib -->main function ,  pyplot --> module which provide redimade function  , plt --> shortcut for use

# print(matplotlib.__version__)

""" 
x axis --> horizontal , y axis --> vertical 

"""

x = [1,2,3,4]
y = [10 ,20 ,15,25]

# plt.plot(x , y)  #hori , vert

# plt.show()


# ---------Example 2------------

a = ['Mon' , 'Tues' , 'Wed' , 'Thur' , 'Fri']  #x-axis
b = [10 , 15, 7 , 20 , 12]   #y-axis


plt.plot(a,b)
plt.title('Ration shop sale this week!')
plt.xlabel('Day of the week')
plt.ylabel('Sales per day')
plt.show()

