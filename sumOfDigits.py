def sumOfDigits(n):
    if n < 1:
        return 0
    return n%10 + sumOfDigits(n//10)

print(sumOfDigits(1219))