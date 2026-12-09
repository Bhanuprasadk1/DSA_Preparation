def second_largest(arr):
    m = max(arr)
    arr = [i for i in arr if i != m]
    return max(arr)


def second_smallest(arr):
    m = min(arr)
    arr = [i for i in arr if i != m]
    return min(arr)


n = [12, 35, 1, 10, 34, 1]

print(second_largest(n))
print(second_smallest(n))