arr = [2, 4, 6, 8]

suffix = [0] * len(arr)

total = 0

for i in range(len(arr) - 1, -1, -1):
    total += arr[i]
    suffix[i] = total

print(suffix)