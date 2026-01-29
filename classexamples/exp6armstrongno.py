num = int(input("Enter a number: "))    # example: 153
sum = 0
temp = num

while temp > 0:
    digit = temp % 10
    sum += digit ** 3     # cube of each digit
    temp //= 10

if num == sum:
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong number")
