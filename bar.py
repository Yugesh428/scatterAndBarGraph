import matplotlib.pyplot as plt

# Categories
fruits = ['Apple', 'Banana', 'Orange', 'Mango']

# Values
quantity = [10, 15, 7, 12]

# Create bar graph
plt.bar(fruits, quantity, color='green')

# Add title and labels
plt.title("Fruit Quantity")
plt.xlabel("Fruits")
plt.ylabel("Quantity")
plt.grid(True, linestyle=':', color='gray')

plt.show()
