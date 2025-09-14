# ------------Scatter-----------------------


import matplotlib.pyplot as plt

hour_study = [1, 2, 3, 4, 5, 6, 7, 8]
exam_score = [35, 40, 50, 55, 60, 65, 70, 80]

# plt.scatter(hour_study, exam_score, color='blue', marker='^', label='Exam Score')


# plt.xlabel('Hours Studied')
# plt.ylabel('Exam Score')
# plt.title('Hours Studied vs Exam Score')
# plt.legend()
# plt.show()

# find the co relation between two variables
# temparature vs icecream sale
# advertise vs sale

# Example 2

plt.scatter([1,2,3] , [50 , 80 , 70] ,color='blue' , label='class A')
plt.scatter([1,2,3] , [60 , 40 , 90] ,color='orange' , label='class B')

plt.title('comparison between two classes .')

plt.xlabel('Hours Studied')
plt.ylabel('Exam Score')
plt.legend()
plt.grid(True)
plt.show()