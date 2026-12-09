arr = [2, 4, 6, 8, 10]

prefix = [0]

for num in arr:
    prefix.append(prefix[-1] + num)

left = 1
right = 3

result = prefix[right + 1] - prefix[left]

print(result)