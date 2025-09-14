            #---------Dot product-------------
import numpy as np


l1 = [1,2,3] 
l2 = [4,5,6] 
a1 = np.array(l1)
a2 = np.array(l2)

dot = 0
for i in range(len(l1)):
    dot += l1[i] * l2[i]
# print(dot)


dot2 = np.dot(a1 , a2)
# print(dot2)


sum1 = a1 * a2
dot3 = np.sum(sum1)
# print(dot3)  

sum2 = a1 * a2
dot4 = (a1*a2).sum()
# print(dot4)

dot5 = a1 @ a2
# print(dot5)



            # ---------------Speed Test array vs list ------------

from timeit import default_timer as timer


a = np.random.randn(1000)
b = np.random.randn(1000)


A = list(a)
B = list(b)

T = 1000

# using python list
def dot1():
    dot = 0
    for i in range(len(A)):
        dot += A[i]*B[i]
    return dot


start = timer()
for t in range(T):
    dot1()

end = timer()
t1 = end-start 


# using numpy arrays
def dot2():
    return np.dot(a,b)


start = timer()
for t in range(T):
    dot2()

end = timer()
t2 = end-start

print('list cal ' , t1)
print('numpy dot cal ' , t2)
print('ratio : ', t1/t2)

