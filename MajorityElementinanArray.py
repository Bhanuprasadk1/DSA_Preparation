arr = [2, 2, 1, 1, 1, 2, 2]

m = 0
v = 0
for i in list(set(arr)):
    k = arr.count(i)
    if k > m:
        m = k
        v = i
if len(arr)/2 < m:
    print(v)
else:
    print(-1)
