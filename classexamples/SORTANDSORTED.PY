'''numbers = [5, 2, 9, 1]
print(sorted(numbers))
sprint(sorted(["apple", "banana", "kiwi"], key=len))
# Sorts based on length of each word

print(sorted([5, 2, 9, 1], reverse=False))
print(sorted([5, 2, 9, 1], reverse=True))'''
l = [3, 1, 4, 2]
l.sort()
print(l)
# Output: [1, 2, 3, 4]
words = ["cat", "elephant", "dog"]
words.sort(key=len)
print(words)
# Output: ['cat', 'dog', 'elephant']
l = [3, 1, 4, 2]
l.sort(reverse=True)
print(l)
# Output: [4, 3, 2, 1]

