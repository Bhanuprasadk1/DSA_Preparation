def greatestCommonDivisor(a,b):
    if b == 0:
        return a
    return greatestCommonDivisor(b, a%b)

a = 10
b = 29
if a < b:
    b, a = a,b
print(greatestCommonDivisor(a, b))
