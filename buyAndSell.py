prices = [7, 10, 5, 3, 1, 20]
# m = 0
# for i in range(len(prices)-1):
#     k = max(prices[i+1:])
#     if k - prices[i] > m:
#         m = k - prices[i]
# print(m)

minp = 0
maxp = 0
for i in prices:
    if i < minp:
        minp = i
    else:
        current = minp - i
        if maxp < current:
            maxp = current
print(maxp)

