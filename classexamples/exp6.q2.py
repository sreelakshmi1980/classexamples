d1 = {}

n = int(input("Enter number of elements: "))

for i in range(n):
    key = input("Enter key: ")
    value = input("Enter value: ")
    d1[key] = value

# Create second dictionary by swapping key and value
d2 = {}

for k in d1:
    d2[d1[k]] = k

print("\nOriginal Dictionary:")
print(d1)

print("Swapped Dictionary:")
print(d2)
