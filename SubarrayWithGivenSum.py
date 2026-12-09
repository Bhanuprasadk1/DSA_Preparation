arr = [1, 2, 3, 7, 5]
K = 12

d = {}
p = 0
for i in range(len(arr)):
    if p + arr[j] == K:
        break
    p = arr[i]
    for j in range(i+1, len(arr)):
        p = p + arr[j]
        if p == K:
            print(i+1, j+1)
            break

    