t = (10, 20, 30, 20)

len(t)            # 4
t[1]              # 20
t[1:3]            # (20, 30)
20 in t           # True
t.count(20)       # 2, how many times 20 appears
t.index(30)       # 2, position of the first 30
print(t + (40,) )        # (10, 20, 30, 20, 40), makes a NEW tuple
#t[0] = 99         # TypeError: 'tuple' object does not support item assignment