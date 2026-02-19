import matplotlib.pyplot as plt
import numpy as np

xaxis=np.array([10,15,20,25,30,35,40])
yaxis=np.array([100,150,200,250,300,350,400])

plt.plot(xaxis,yaxis)

#We want label our data the we uset plt.xlabel and plt.ylabel 
plt.xlabel("Purchase")
plt.ylabel("Sell")

# Using title we cane give the title of the graph plt.title("Sales Report")
plt.title("Sales Report 2025")

#To more visibilty the we used the plt.grid()
plt.show()