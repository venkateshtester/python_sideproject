fruits = ["apple", "banana", "cherry"]
mixed = [1, "two", 3.0, True]        # allowed, though you rarely want this

# Indexing: starts at 0; negative counts from the end
print(fruits[0])      # apple
print(fruits[-1])     # cherry (last item)

# Slicing: [start:stop:step], stop is EXCLUDED (like range)
nums = [10, 20, 30, 40, 50]
print(nums[1:4])      # [20, 30, 40]
print(nums[:2])       # [10, 20]
print(nums[::2])      # [10, 30, 50]
print(nums[::-1])     # reversed copy

# Changing a list (lists are mutable)
fruits.append("mango")           # add at end
fruits.insert(1, "kiwi")         # add at index 1
fruits.extend(["fig", "lime"])   # add many
fruits.remove("banana")          # remove first matching value
last = fruits.pop()              # remove and return last item
fruits[0] = "green apple"        # replace by index

print(len(fruits), "kiwi" in fruits)   # size, membership check

# Sorting
scores = [72, 95, 60]
scores.sort()               # sorts IN PLACE, returns None
print(sorted(scores, reverse=True))   # returns a NEW list, original unchanged
# ---------- More list examples ----------

# Looping over a list
colors = ["red", "green", "blue"]
for color in colors:
    print(color)

# Index + value together
for i, color in enumerate(colors):
    print(i, color)

# Finding things
nums = [4, 8, 15, 8, 23, 8]
print(nums.count(8))        # 3 -> how many times 8 appears
print(nums.index(15))       # 2 -> position of first 15
print(max(nums), min(nums), sum(nums))   # 23 4 66

# Reversing
letters = ["a", "b", "c"]
letters.reverse()           # reverses IN PLACE
print(letters)              # ['c', 'b', 'a']

# Copying (b = a does NOT copy, both names point to the same list)
a = [1, 2, 3]
b = a
b.append(4)
print(a)                    # [1, 2, 3, 4] -> a changed too!
c = a.copy()                # a real copy (same as a[:] or list(a))
c.append(5)
print(a, c)                 # [1, 2, 3, 4] [1, 2, 3, 4, 5]

# Joining lists
print([1, 2] + [3, 4])      # [1, 2, 3, 4]
print([0] * 3)              # [0, 0, 0]

# List comprehension: build a list in one line
squares = [n ** 2 for n in range(1, 6)]
print(squares)              # [1, 4, 9, 16, 25]

evens = [n for n in range(1, 11) if n % 2 == 0]
print(evens)                # [2, 4, 6, 8, 10]

# Nested list (list of lists)
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(matrix[1][2])         # 6 -> row 1, column 2
for row in matrix:
    print(row)

# Splitting a string into a list, and joining it back
words = "python is fun".split()
print(words)                # ['python', 'is', 'fun']
print("-".join(words))      # python-is-fun

# Sorting with a key
names = ["Charlie", "al", "Bob"]
names.sort(key=len)         # sort by length
print(names)                # ['al', 'Bob', 'Charlie']
print(sorted(names, key=str.lower))   # alphabetical, ignoring case

# Removing items
items = [1, 2, 3, 4, 5]
del items[0]                # delete by index
removed = items.pop(1)      # remove index 1 and return it
items.clear()               # remove everything
print(items)                # []

# Removing duplicates (order kept)
data = [3, 1, 3, 2, 1]
unique = []
for x in data:
    if x not in unique:
        unique.append(x)
print(unique)               # [3, 1, 2]




# Unpacking
first, second, *rest = [10, 20, 30, 40]
print(first, second, rest)  # 10 20 [30, 40]

# Swapping two values
x, y = 1, 2
x, y = y, x
print(x, y)                 # 2 1


marks = [72, 45, 88]

marks.append(60)      # add to the end        -> [72, 45, 88, 60]
marks.insert(1, 99)   # insert 99 at position 1 -> [72, 99, 45, 88, 60]
marks.remove(45)      # remove the first item equal to 45 -> [72, 99, 88, 60]
last = marks.pop()    # remove and return the last item -> last is 60
marks.sort()          # sort in place -> [72, 88, 99]
