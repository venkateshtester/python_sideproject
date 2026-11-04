d = {"a": 1, "b": 2, "c": 3}

d.keys()        # all keys:   a, b, c
print(d)
d.values()      # all values: 1, 2, 3
print(d)
d.items()       # (key, value) pairs
print(d)
d.pop("b")      # removes "b" and gives back 2
print(d)
d.update({"c": 30, "z": 26})   # merges: changes c, adds z
print(d)

student = {"name": "Maya", "marks": {"maths": 90, "science": 85}}
print(student["marks"]["maths"])    # 90


students = [
    {"name": "Asha", "marks": 80},
    {"name": "Ravi", "marks": 55},
]
print(students[0]["name"])      # Asha

for s in students:
    print(s["name"], s["marks"])

ages = {"Asha": 25, "Ravi": 30, "Meena": 28}

for name, age in ages.items():
    print(f"{name} is {age}")

students = {"Asha": 75, "Ravi": 55, "Meena": 80}

for name, marks in students.items():
    if marks > 60:
        print(name)

average = sum(students.values()) / len(students)
print("Average marks:", average)   

words = ["tea", "coffee", "tea", "milk", "tea", "coffee"]

counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1

print(counts)

scores = {"Asha": 80, "Ravi": 55, "Meena": 92}

highest_name = None
highest_score = 0

for name, score in scores.items():
    if score > highest_score:
        highest_name = name
        highest_score = score

print(highest_name)  # Meena



