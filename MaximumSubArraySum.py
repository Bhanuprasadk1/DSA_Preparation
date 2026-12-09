# n = [2, 1, 3, -44, 1, 2, 1, 5, 4]
# k = []
# for i in range(len(n)-1):
#     p = n[i]
#     k.append(p)
#     for j in range(i+1, len(n)):
#         p += n[j]
# print(max(k))


k = [-2,-3,4,-1,-2,1,5,-3]
n = -1
for i in range(len(k)):
    for j in range(i+1, len(k)):
        s = sum(k[i:j+1])
        if s > n:
            n = s 

print(n)