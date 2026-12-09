def palindrome(str, index):
    if index == 0:
        return str[index]
    return str[index] + palindrome(str, index-1)

str = "BhanunahB"
print(str == palindrome(str, len(str)-1))