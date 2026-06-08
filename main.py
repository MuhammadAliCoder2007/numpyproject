import numpy as np
from numpy import random

x = random.normal(loc=0.0005,scale= 0.02, size=(1000))
mean = np.mean(x)
std = np.std(x)

# returns = np.array([0.10, -0.05, 0.20])

# print(x[:10])
# print("Mean:",mean)
# print("Standard Deviation:",std)


starting_price = 100

growthFactors = 1 + x
results = 100 * np.cumprod(growthFactors)

final_price = results[-1]
highest_price = np.max(results)
lowest_price = np.min(results)
avg_price = np.mean(results)

max_index = np.max(x)
bestDayReturn = max_index*100

min_index = np.min(x)
worstDayReturn = min_index*100


# print(f"{final_price:.2f}, {highest_price:.2f}, {lowest_price:.2f}, {avg_price:.2f}, {bestDayReturn:.2f}% ,{worstDayReturn:.2f}% ")


print("Day\tReturn\t\tPrice")

for i in range(1000):
    print(f"{i+1}\t{x[i]:.4f}\t\t{results[i]:.2f}")
# print(result)
