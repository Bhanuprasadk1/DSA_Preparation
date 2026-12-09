arr = [12, 35, 1, 10, 34, 1]

first = float('-inf')
second = float('-inf')
for i in arr:
    if i > first:
        if i > second:
            second = first
        first = i
    elif i > second and i < first:
        second = i

if second < float('-inf'):
    print(-1)
else:
    print(second)