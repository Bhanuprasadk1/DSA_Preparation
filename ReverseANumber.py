def reverseANumber(n):
    if n < 1:
        return ""
    return str(n%10) + reverseANumber(n//10)

print(int(reverseANumber(12934)))