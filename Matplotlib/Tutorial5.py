#  Histgrams----------------------

import matplotlib.pyplot as plt

""" 
0 - 50 -->
50 - 100 -->
100 - 120 -->

plt.hist(data , bins = number of bins , color = 'color name' edgecolor = 'black')

 """

scores = [25,58,96,55,47,23,41,58,52,63,14,55,25,63,78,95]

plt.hist(scores , bins = 8 , color = 'black')

plt.xlabel('Score Range')
plt.ylabel('Number of sutdents')
plt.title('Score distribution of students .')
plt.show()

# Height of bar = No. of students in that range .