import numpy as np

# print(np.__version__)
            # -----------Array Basics ------------------
a = np.array([1,3,4,11,2,300])


# Creating a rank 2 Array
arr = np.array([[1, 2, 3],
                [4, 5, 6]])
# print(a)
# print(a.shape)
# print(a.dtype)
# print(a.ndim)
# print(a.size)
# print(a.itemsize)


# print(a[2])
a[1] = 52
# print(a)

b = np.array([2,2,2])

c = b * np.array([2,3,2])
# print(c)


            # ------Difference List vs array---------

l = [1,2,3]  #list
d = np.array([16 , 81 , 121])


# l.append(4)
# l = l + [4]
l = l * 2  #it repeat list 2 times
# print(l)

# d.append(4)   error doesnot have any attribute called append
# d = d + np.array([4])   #add 4 with each element (d = d + 2)
# d = d *2

# print(d)



# sqrt , log
# d = np.sqrt(d)
d = np.log(d)
print(d)