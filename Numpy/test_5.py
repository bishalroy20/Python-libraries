# --------------Broadcasting--------------
 
import numpy as np

x = np.array([[2,3,1] , [5,6,9] , [5,8,9] , [4,7,8]])
a = np.array([1,0,2])

y = x+a
# print(y)

            # -----------Function and Axes-----------

b = np.array([[2, 5 ,8 ,9 ,6 ,3] , [ 7,8,9,5,4,7]])

# print(b.sum())
# print(b.sum(axis=0))
# print(b.sum(axis=1))

# print(b.mean(axis=1))
# print(b.mean(axis=0))
# print(b.mean(axis=None))

# print(b.var())   #default -- axis = none

""" 
compute the variance of elements in an array. Variance is a statistical measure that quantifies the spread or dispersion of data points around the mean.  """

# print(b.std(axis = None))  #std = standerd deviation
# print(np.std(b , axis=None))

# print(a.min())
# print(a.max())


                #-----------Datatypes------------

# z = np.array([1, 2, 3] )
z = np.array([1, 2, 3.0] )
# print(z.dtype)

                # ----------copying--------------

c = np.array([85,89,88])

# d = c.copy()  #will not the same location
d = c   #same location
d[0] = 99
# print(d)
# print(c) #c[0] == 99 is same location both d and c .



                #-------------Generating arrays-----------------

e = np.zeros((2,3))

# print(e)

f = np.ones((2,2))
# print(f)  #dtype : float64

g = np.full((2,3) , 5.2)
# print(g)


i = np.eye((3))  #diagonal 1.0
# print(i)

h = np.arange(15)  
# print(h)

j = np.linspace(0 , 10 , 5 )   # start , end , number
print(j)