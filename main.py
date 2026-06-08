import numpy as np
from numpy import random

x = random.normal(loc=0.0005,scale= 0.02, size=(1000))
mean = np.mean(x)
std = np.std(x)

returns = np.array([0.10, -0.05, 0.20])

# print(x[:10])
# print("Mean:",mean)
# print("Standard Deviation:",std)


starting_price = 100

growthFactors = 1 + x
result = 100 * np.cumprod(growthFactors)


print(result)
