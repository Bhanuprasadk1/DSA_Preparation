nums = [1, 2, 3, 4, 5, 6, 7]
s = len(nums)
k = 6 % s
if k < s:
    print(nums[s-k:]+nums[:s - k])
else:
    print("index out of range")

