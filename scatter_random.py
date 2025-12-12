import numpy as np
import matplotlib.pyplot as plt

# 1. Create random data
x = np.random.randint(1, 50, 20)  # 20 random numbers from 1 to 50
y = np.random.randint(1, 50, 20)

# 2. Create scatter plot
plt.scatter(x, y, color='blue', marker='o')

# 3. Add title and labels
plt.title("Random Scatter Plot")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.grid(True, linestyle=':', color='gray')

# 4. Show plot
plt.show()
