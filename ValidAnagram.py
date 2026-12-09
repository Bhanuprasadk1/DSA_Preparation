#Appraoch 1
s1 = list("listen")
s2 = list("silent")

s1.sort()
s2.sort()
if s1 == s2:
    print(True)
else:
    print(False)


#Approach 2
k = 0
p = {}

for i in s1:
    if i not in p:
        k[i] = [s1.count(i), s2.count(i)]
        



