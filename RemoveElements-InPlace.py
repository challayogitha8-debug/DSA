arr = [3, 2, 2, 3]

value = 3

position = 0

for i in range(len(arr)):

    if arr[i] != value:

        arr[position] = arr[i]

        position += 1

print(arr[:position])