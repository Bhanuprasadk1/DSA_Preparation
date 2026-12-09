n = 6
s = list("111011")
k = 7
a = 2
b = 1
for i in range(s.index('1'),len(s)):
    if b < a:
        if '0' in s[i:]:
            if k - b >= 0:
                print(s[i+1:])
                m = s[i+1:].index('0')
                s[i] = '0'
                s[m] = '1'
                k -= b
    else:
        if s[i] != '0':
            if k - a >= 0:
                s[i] = '0'
                k -= a

    if k < a and k < b:
        break 
print(s)

