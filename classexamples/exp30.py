'''Example13: Write a program to find factorial of a given integer.
Program:'''
num=5
factorial = 1
for i in range(1,num + 1):
       factorial = factorial*i
print("The factorial of",num,"is",factorial)