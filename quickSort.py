def quickSort(arr):
    if len(arr) <= 1:
        return arr
    #For middle element as a pivot if last element as a pivot no need of below two lines
    mid = len(arr) // 2
    arr[mid], arr[-1] = arr[-1], arr[mid]

    pivot = arr[-1]
    i = -1
    j = 0

    while j < len(arr)-1:
        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

        j += 1

    arr[i+1], arr[-1] = arr[-1], arr[i+1]

    left = quickSort(arr[:i+1])
    right = quickSort(arr[i+2:])

    return left + [pivot] + right


arr = [10, 20, 5, 9, 4, 8, 11]
print(quickSort(arr))