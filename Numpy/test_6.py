#----------Random numbers-----------

import numpy as np

a = np.random.random((3,2))   #between 0 and 1
# print(a)

b = np.random.randn(5)   #normal / gaussian

# print(a.mean() , a.var())

c = np.random.randint(3 , 10 , size=(3,3))

# print(c)


# d = np.random.choice(3 , size= 10)
d = np.random.choice([1,-2,-4] , size= 10)
# print(d)


        #--------Linear algebra(np.linalg)-----------

e = np.array([[2,3] , [3,2]])
eigenvalues , eigenverctors = np.linalg.eig(e)

# print(eigenvalues)
# print(eigenverctors)

# vec * val = e @ vec
f = eigenverctors[: , 0] * eigenvalues[0]
# print(f)

g = e @ eigenverctors[: , 0]
# print(g)

# print(np.allclose(f , g))

# ex 2 --------------

A = np.array([[1,1] , [1.5 , 4.0]])
B = np.array([2200 , 5050])

ans = np.linalg.solve(A , B)


# ans = np.linalg.inv(A).dot(B)
# print(ans)


                #-----------Loading data from ------------

# np.loadtxt , np.genfromtxt

data = np.loadtxt('data.csv' , delimiter=' ' , dtype=str)
print(data)
print(data.shape)