numbers = []

n = int(input("Enter number of elements: "))

for i in range(n):
    num = int(input("Enter number: "))
    numbers.append(num)

# Remove duplicates
unique_numbers = []
for i in numbers:
    if i not in unique_numbers:
        unique_numbers.append(i)

# Sort in ascending order
unique_numbers.sort()

print("Sorted list without duplicates:", unique_numbers)
