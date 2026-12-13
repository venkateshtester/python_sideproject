import json


# Exercise 1: safe_int
def safe_int(text):
    try:
        return int(text)
    except ValueError:
        return None


print(safe_int("42"), safe_int("abc"), safe_int(""))


# Exercise 2: read_text
def read_text(path):
    try:
        with open(path) as f:
            return f.read()
    except FileNotFoundError:
        print(f"file not found: {path}")
        return ""


print(read_text("notes.txt"))
print(repr(read_text("missing.txt")))


# Exercise 3: save and load JSON
profile = {"name": "Venkatesh", "skills": ["python", "selenium"], "active": True}
with open("profile.json", "w") as f:
    json.dump(profile, f, indent=2)
with open("profile.json") as f:
    loaded = json.load(f)
print(loaded["skills"])


# Exercise 4: load_config
def load_config(path):
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError:
        print("no config, using defaults")
        return {}
    except json.JSONDecodeError:
        print("config is broken")
        return {}


with open("good.json", "w") as f:
    f.write('{"debug": true}')
with open("broken.json", "w") as f:
    f.write("{'debug': true}")  # single quotes -> invalid JSON

print(load_config("good.json"))
print(load_config("nope.json"))
print(load_config("broken.json"))


# Exercise 5: raise your own error
def set_age(age):
    if not 0 <= age <= 120:
        raise ValueError("age must be between 0 and 120")
    return age


try:
    set_age(200)
except ValueError as e:
    print(e)
