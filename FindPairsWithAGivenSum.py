n = [2, 7, 11, 15, 3, 19]
target = 26
k = []
for i in range(0, len(n)-1):
    for j in range(i+1, len(n)):
        if n[i] + n[j] == target:
            if([n[i], n[j]] or [n[j], n[i]]) not in k:
                k.append([n[i], n[j]])
for i in k:
    print((i[0], i[1]))
