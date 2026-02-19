import matplotlib.pyplot as plt
import numpy as np

yaxis=np.array([20,30,40,10])

name=np.array(["Import","Export","Sales","Finace"])

plt.title("Sales Report")
plt.pie(yaxis,labels=name)
plt.show()