colors = {"red", "blue", "green"}
colors.add("yellow")
colors.add("red")
print("Size:",len(colors))
print("red in set:", "red" in colors)
print("yellow in set:", "yellow" in colors)

print("_"*30)

nums = {1, 2, 2, 3, 4, 4, 5, 1}
print("Unique values:", nums)
print("Count of unique values:",len(nums))

print("_"*30)

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print("Union:",a.union(b))
print("Intersection:", a & b)
result = a - b
print("In a but not in b:", result)

print("_"*30)

