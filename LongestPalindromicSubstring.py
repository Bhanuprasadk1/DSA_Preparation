s = "cbbd"
k = []
for i in range(len(s)):
    for j in range(i+1, len(s)):
        k.append(s[i: j+1])
n = 0
t = ""
for i in k:
    if i == i[::-1]:
        if len(i) > n:
            n = len(i)
            t = i
print(t)