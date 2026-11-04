# Problem 1
t = (10, 20, 30, 40)
print(t[::-1])

# Problem 2
a, b = 1, 2
a, b = b, a
print(a, b)

# Problem 3
first, *rest = (1, 2, 3, 4)
print(first)
print(rest)
print(type(rest))

# Problem 4
t2 = (1, [2, 3])
t2[1].append(4)
print(t2)


# Tuple practice problems

# Problem 5: Create a tuple of five numbers and print its first and last items.
numbers = (1, 2, 3, 4, 5)
print(numbers[0])
print(numbers[-1])

# Problem 6: Given this tuple, print the items from index 1 through index 3.
colors = ("red", "green", "blue", "yellow", "purple")

print(colors[1:4])

# Problem 7: Count how many times 2 appears in this tuple.
numbers = (1, 2, 3, 2, 4, 2, 5)
print(numbers.count(2)) 


# Problem 8: Find the index of "banana" in this tuple.
fruits = ("apple", "banana", "cherry", "orange")
print(fruits.index("banana"))

# Problem 9: Join these two tuples and print the result.
tuple_a = (10, 20, 30)
tuple_b = (40, 50)
joined = tuple_a + tuple_b
print(joined)


# Problem 10: Unpack the tuple into name, age, and city, then print each value.
person = ("Maya", 21, "Mumbai")
name, age, city = person
print(name)
print(age)
print(city)

# Problem 11: Convert this tuple to a list, add "Python", then convert it back
# to a tuple and print the result.
languages = ("Java", "C", "JavaScript")

languages_list = list(languages)
languages_list.append("Python")
languages = tuple(languages_list)

print(languages)


