arr = [1, 5, 7, -1, 5]
K = 10

m = 0
for i in range(len(arr)-1):
    for j in range(i+1, len(arr)):
        if arr[i]+arr[j] == K:
            m += 1
print(m)