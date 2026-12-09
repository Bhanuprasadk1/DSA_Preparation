arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

currentSum = arr[0]
maxSum = arr[0]

for i in range(1, len(arr)):
    currentSum = max(arr[i], currentSum + arr[i])
    maxSum = max(maxSum, currentSum)

print(maxSum)