import array as ar

arr = ar.array('I', [10, 20, 80, 79, 57, 68, 47, 45, 69, 89, 78])
arr2 = ar.array('I', [34, 24, 5, 9, 7, 8, 4, 11])
arr.extend(arr2)

n = len(arr)

for i in range(n - 1):
    for j in range(n - 1 - i):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
print(arr)
