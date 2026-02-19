import matplotlib.pyplot as plt
import numpy as np

yaxis=np.array([15,20,30,35])

city=np.array(["Delhi","Mumbai","Pune","Nagapur"])

plt.title("Poulation Report 2024")
plt.pie(yaxis,labels=city)
plt.show()