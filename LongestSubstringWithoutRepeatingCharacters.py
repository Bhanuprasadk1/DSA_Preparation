str = "abcdefghijklmnopqrstuvwxyzabcde"
t = 0
for i in range(len(str)):
    s = str[i]
    for j in range(i+1, len(str)):
        if str[j] not in s:
            s += str[j]
            m = len(s)
            if m > t:
                t = m
        else:
            break
print(t) 