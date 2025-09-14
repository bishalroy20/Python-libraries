            #----------Multidimensional array (nd-array)---------

import numpy as np

a = np.array([[1,2] , [3,4]])

# print(a)
# print(a.shape)

# print(a[0][0])
# print(a[ : , 0])  # column print hobe 0 index er
# print(a[ 1 , : ])

# print(np.linalg.det(a))   #compute the determinant of a square matrix.


c = np.diag(a)
# print(np.diag(c))




        #-------------Array indexing/slicing/boolean indexing-----------

# ex 1 --------
b = np.array([[1,2] , [3,4]])


c = b[0]
# print(c)

d = np.array([[1,2,3] , 
              [3,4,5],
              [5,6,7] ])

# e = d[0 , 1:3]
# e = d[:, 2]

e = d[-1,-2]

# print(e)

# ex 2 ---
f = np.array([[10, 20, 30],
              [40, 50, 60],
              [70, 80, 90]])


bool_index = f > 50  

# print(bool_index)
# print(f[bool_index])

# ex 3---
g = np.array([[1,2] , [3,4] ,[5,6]])

# print(g[ g > 4])

h = np.where(g>3 , g , -1)   #ternary operator if true g else -1
# print(h)  


# ex 4-------
i = np.array([10,25,65,69,85,89,77])

even = np.argwhere(i%2==0).flatten()   #all even values are now in even
print(i[even])
