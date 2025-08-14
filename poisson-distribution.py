import numpy as np
import matplotlib.pyplot as plt


weights = np.random.normal(loc=65,scale=5,size=28000000)
weights
min = np.min(weights)
max = np.max(weights)
min
bin_width = (max - min)/30
bin_width
plt.xlabel("weight (in kg)")
plt.ylabel("frequency")
plt.hist(weights,bins=500)
