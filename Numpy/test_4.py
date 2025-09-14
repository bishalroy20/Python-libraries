        #------------Reshape----------------

import numpy as np

a = np.arange(1,7)
 
# print(a)
# print(a.shape)

# reshape : it is used to make (row * column) matrix
b = a.reshape((3,2))
# print(b)

# c = a[np.newaxis , :]
c = a[: , np.newaxis]
# print(c.shape)
# print(c)



        # ------------ Concatenation----------
    
d = np.array([[1,2,3] , [2,3,42]])

e = np.array([[5,6]])

# f = np.concatenate((d,e) , axis = 0)
# f = np.concatenate((d,e) , axis = None)
# f = np.concatenate((d,e) , axis = 1)   error occure
f = np.concatenate((d,e.T) , axis = 1)   # T -- transpose

# print(f)


# ex 2--------
# hstack -- horizontaly  , vstack ----verticaly stack

g = np.array([1,2,5,8])
h = np.array([9,8,8,3])

# i = np.hstack((g,h))
i = np.vstack((g,h))
print(i)