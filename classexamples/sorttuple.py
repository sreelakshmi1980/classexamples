# Original list
tuples = [(3, 2), (1, 4), (2, 1)]

# Default sort (by first element)
tuples.sort()
print("Tuples sorted by first value:", tuples)

# Re-create list
tuples = [(3, 2), (1, 4), (2, 1)]

# Swap elements, sort, then swap back
temp = [(b, a) for (a, b) in tuples]
temp.sort()
tuples = [(a, b) for (b, a) in temp]

print("Tuples sorted by second value:", tuples)
