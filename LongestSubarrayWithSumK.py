arr = [1, 2, 3, 1, 2, 3]
k = 6

n = 0
for i in range(len(arr)):
    for j in range(i+1, len(arr)):
        t = len(arr[i:j+1])
        if sum(arr[i:j+1]) == k and t > n:
            n = t
            break 
print(n)