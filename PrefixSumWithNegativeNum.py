arr = [3, -2, 5, -1, 4]

prefix = []
total = 0

for num in arr:
    total += num
    prefix.append(total)

print(prefix)