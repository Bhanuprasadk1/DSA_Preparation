def countDigits(n, count=0):
    if n < 1:
        return count
    count = count + 1
    return countDigits(n//10, count)

print(countDigits(12398787))