# Create list of fruits
fruits = ["apple", "banana", "mango", "orange", "grapes"]

print("Fruits from last index to first index:")
for i in range(len(fruits) - 1, -1, -1):
    print(fruits[i], "Length:", len(fruits[i]))

# Create another list with reverse of each element
reverse_fruits = []

for item in fruits:
    reverse_fruits.append(item[::-1])

print("\nList containing reverse of each fruit:")
print(reverse_fruits)
