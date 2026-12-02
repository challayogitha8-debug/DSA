def search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i

    return -1

arr = [10, 20, 30, 40, 50]
print(search(arr, 10))