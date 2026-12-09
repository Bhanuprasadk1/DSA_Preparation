myList = [1, 2, 3, 4, 5, 6, 8, 9, 10]

def FindMissing(list, n):
    s1 = n * (n+1) // 2
    s2 = sum(list)
    print(s1 - s2)

FindMissing(myList, len(myList)+1)