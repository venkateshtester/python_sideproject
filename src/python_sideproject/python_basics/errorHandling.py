try:
    print(10 / 0)
except ZeroDivisionError:
    print("oops")
print("done")


try:
    n = int("abc")
except ValueError:
    print("zero")
print("after")

try:
    x = int("42")
except ValueError:
    print("bad")
else:
    print("good", x)
finally:
    print("always")


try:
    x = int("42")
except ValueError:
    print("bad")
else:
    print("good", x)
finally:
    print("always")

def check_age(age):
    if age < 0:
        raise ValueError("age cannot be negative")
    return age

try:
    check_age(-5)
except ValueError as e:
    print("caught:", e)

d = {"a": 1}
try:
    print(d["b"])
except KeyError as e:
    print("missing", e)