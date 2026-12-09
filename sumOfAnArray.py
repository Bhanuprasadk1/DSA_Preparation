def sumOfAnArray(arr, index = 0):
    if index == len(arr):
        return 0
    return arr[index] + sumOfAnArray(arr, index + 1)

print(sumOfAnArray([1,2,3,4,5,9]))