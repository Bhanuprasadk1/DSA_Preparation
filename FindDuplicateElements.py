n = [1, 2, 3, 2, 4, 5, 1, 6, 3, 6, 4, 5]
m = []

for i in range(len(n)):
    c = n[i]
    if i == 0:
        if c in n[i+1:]:
            if c not in m:
                m.append(c)
    elif i == len(n) - 1:
        if c in n[:i]:
            if c not in m:
                m.append(c)
    elif c in n[:i] or c in n[i+1:]:
        if c not in m:
            m.append(c)

print(m)