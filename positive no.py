# print all positive numbers from given lists

list1 = [12, -7, 5, 64, -14]
list2 = [12, 14, -95, 3]

pos1 = []
for n in list1:
    if n > 0:
        pos1.append(n)

pos2 = []
for n in list2:
    if n > 0:
        pos2.append(n)

print("Input: list1 =", list1)
print("Output:", ", ".join(str(x) for x in pos1))

print("Input: list2 =", list2)
print("Output:", pos2)
