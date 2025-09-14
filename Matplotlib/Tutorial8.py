# -------------saving figure --------------

# savefig('filename with ext' , dpi = value , bbox_inches = 'tight')


import matplotlib.pyplot as plt
""" dpi = image resolution .300 - for good or report .
bbox_inches = size . 
path -- foldername/filename.pdf.
"""

x = [5,9,6,8,7]
y = [25,87,89,22,55]

plt.plot(x,y)

plt.title('Simple line plot')
plt.xlabel('X axis')
plt.ylabel('Y axis')

plt.savefig('line_plot.png' , dpi = 300 , bbox_inches = 'tight')

plt.show()