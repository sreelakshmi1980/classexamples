numbers = [4, 2, 1, 3]
result = sorted(numbers)
print(result)
print(numbers)

numbers = [4, 2, 1, 3]
r=numbers.sort()
print(numbers)
print(r)


# 2. Sorting strings
words = ["banana", "apple", "kiwi"]
words.sort()
print("Sorted strings:", words)

# 3. Sorting strings by length
words_len = ["apple", "kiwi", "banana"]
words_len.sort(key=len)
print("Strings sorted by length:", words_len)

# 4. Sorting tuples
tuples = [(3, 2), (1, 4), (2, 1)]
tuples.sort()  # sorts by first element
print("Tuples sorted by first value:", tuples)



# 6. Sorting a set (use sorted())
s = {4, 1, 7, 2}
print("Sorted set:", sorted(s))

# 7. Sorting dictionary (keys)
d = {"k3": 3, "k1": 1, "k2": 2}
print("Dictionary keys sorted:", sorted(d))

# 8. Sorting dictionary by values
print("Dictionary sorted by values:", sorted(d, key=d.get))

# 9. Sorting mixed datatype using key=str (allowed)
mixed = [10, "apple", 5, "cat"]
mixed_sorted = sorted(mixed, key=str)
print("Mixed datatypes sorted using key=str:", mixed_sorted)

# 10. Sorting numeric strings + integers using key=int (only if convertible)
mixed_numeric = ["10", "5", 20, 3]
mixed_numeric_sorted = sorted(mixed_numeric, key=int)
print("Mixed numeric data sorted using key=int:", mixed_numeric_sorted)
