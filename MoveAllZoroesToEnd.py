n = [0, 1, 0, 3, 12, 0, 5]
m = []
k = 0
for i in range(len(n)):
    if n[i] == 0:
        m.append(n[i])
    else:
        m.insert(k,n[i])
        k += 1
print(m)
    