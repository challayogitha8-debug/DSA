
# Creating an Array
arr = [10, 20, 30, 40, 50]

print("Original Array:", arr)

# 1. Traversal
print("Array Elements:")
for i in arr:
    print(i)

# 2. Insertion
arr.append(60)
print("After Insertion:", arr)

# 3. Deletion
arr.remove(30)
print("After Deletion:", arr)

# 4. Searching
if 40 in arr:
    print("Element Found")
else:
    print("Element Not Found")

# 5. Updating
arr[0] = 100
print("After Updating:", arr)

# 6. Accessing
print("First Element:", arr[0])

# 7. Length
print("Array Length:", len(arr))