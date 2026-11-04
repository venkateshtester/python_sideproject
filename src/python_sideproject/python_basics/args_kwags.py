def total(*nums):
    return sum(nums)

print(total(1, 2, 3))   # 6
print(total(10))        # 10
print(total())          # 0


def profile(**info):
    return f"{info['name']} | {info['age']} | {info['city']}"

print(profile(name="Asha", age=30, city="Chennai"))   # Asha | 30 | Chennai


def count_options(**opts):
    return len(opts)

print(count_options(model="x", temperature=0.2))   # 2
print(count_options())                              # 0