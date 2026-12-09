arr = [10, 5, 3, 4, 3, 5, 6]
e = -1
for i in range(len(arr)):
    if arr[i] in arr[i+1:]:
        e = arr[i]
        break
print(e)
