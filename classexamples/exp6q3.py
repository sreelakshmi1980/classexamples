# Input sentence
sentence = input("Enter a sentence: ")

# Store each word into LIST1
LIST1 = sentence.split() 

print("\nWords with index:")
index = 0
for word in LIST1:
    print(index, word)
    index = index + 1

# Create LIST2 as a series of numbers
LIST2 = []
for i in range(len(LIST1)):
    LIST2.append(i + 1)

# Use zip() to create LIST3
LIST3 = list(zip(LIST1, LIST2))

print("\nCombined List using zip():")
print(LIST3)