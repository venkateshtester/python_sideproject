def greet(name, greeting="Hello"):
    return f"{greeting}, {name}"

print(greet("Asha"))             # "Hello, Asha"
print(greet("Asha", "Hi"))        # "Hi, Asha"


def f(a, b):
    return a - b

print(f(b=1, a=5))
print(f(1,2))



def is_even(n):
    return n % 2 == 0

print(is_even(4))   # True
print(is_even(7))   # False

def average(nums):
    if not nums:
        return 0
    return sum(nums) / len(nums)

print(average([1, 2, 3, 4]))   # 2.5
print(average([]))             # 0




def count_vowels(text):
    count = 0
    for ch in text.lower():
        if ch in "aeiou":
            count += 1
    return count

print(count_vowels("Hello World"))   # 3
print(count_vowels("AEIOU aeiou"))   # 10



def max_of_two(a,b):
    if a > b:
        return a
    else:
        return b

print(max_of_two(10,20))


#Reverse string

def reverse_string(text):
    result = ""
    for ch in text:
        result = ch + result
    return result

print(reverse_string("hello"))   # olleh
print(reverse_string("Asha"))    # ahsA

#Palindrome
def is_palindrome(text):
    result = ""
    for ch in text:
        result = ch + result
    return text.lower() == result.lower()

print(is_palindrome("Level"))   # True
print(is_palindrome("hello"))   # False



def count_words(text):
    return len(text.split())

print(count_words("hello big world"))   # 3
print(count_words(""))                  # 0


def remove_duplicates(nums):
    result = []
    for n in nums:
        if n not in result:
            result.append(n)
    return result

print(remove_duplicates([1, 2, 2, 3, 1, 4]))   # [1, 2, 3, 4]


def count_evens(nums):
    count = 0
    for n in nums:
        if is_even(n):
            count += 1
    return count

print(count_evens([1, 2, 3, 4, 6]))   # 3


def second_largest(nums):
    unique = sorted(set(nums))
    if len(unique) < 2:
        return None
    return unique[-2]

print(second_largest([5, 1, 9, 7]))   # 7
print(second_largest([4, 4, 4]))      # None
