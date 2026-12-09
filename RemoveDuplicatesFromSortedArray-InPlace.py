arr = [1, 1, 2, 2, 3]

position = 1

for i in range(1, len(arr)):

    if arr[i] != arr[position - 1]:

        arr[position] = arr[i]

        position += 1

print(arr[:position])