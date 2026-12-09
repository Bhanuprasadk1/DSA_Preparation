arr = [10, 20, 5, 9, 4, 8, 11]
m = max(arr)
count = [0] * (m + 1)

for i in range(len(arr)):
    count[arr[i]] += 1

k = []
for i in range(len(count)):
    if count[i] > 0:
        k += [i] * count[i]


print(k)