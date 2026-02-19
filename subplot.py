import matplotlib.pyplot as plt
import numpy as np

#plot 1
xaxis=np.array([10,20,30,40,50])
yaxis=np.array([100,200,300,400,500])
plt.subplot(1,2,1)
plt.plot(xaxis,yaxis)
plt.xlabel("Matches")
plt.ylabel("Runs")
plt.title("Series Score")

#plot 2
xaxis=np.array([1,2,3,4,5])
yaxis=np.array([11,22,33,44,55])
plt.subplot(1,2,2)
plt.plot(xaxis,yaxis)
plt.xlabel("Overs")
plt.ylabel("Wicket")
plt.show()
plt.grid()