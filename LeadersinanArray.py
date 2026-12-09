arr = [16, 17, 4, 3, 5, 2]

l = []


for i in range(len(arr)-1):
    n = max(arr[i+1:])
    if arr[i] > n:
        l.append(arr[i])
l.append(arr[len(arr)-1])

print(l)