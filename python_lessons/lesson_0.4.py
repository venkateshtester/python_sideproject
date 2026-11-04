#set
ids = [101, 102, 101, 103, 102]
unique_ids = set(ids)
print(unique_ids)             # {101, 102, 103}  (order may vary)
print(len(unique_ids))        # 3
print(102 in unique_ids)      # True



allowed = {"admin", "editor", "viewer"}
print("editor" in allowed, "guest" in allowed)


java_skills = {"java", "selenium", "testng", "sql"}
python_skills = {"python", "sql", "pytest", "selenium"}


tags = {"smoke", "regression"}

tags.add("api")
tags.add("smoke")  # Adding an existing item doesn't change the set
print(tags)

tags.remove("regression")
tags.discard("ui")  # No error if "ui" isn't in the set
print(tags)
