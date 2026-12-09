#Approach 1
arr = [1, 1, 2, 2, 3, 4, 4, 5]
print(len(list(set(arr))))

# Approach 2
k = []
s = 0
for i in arr:
    if i not in k:
        k.append(i)
        s += 1
print(s)

