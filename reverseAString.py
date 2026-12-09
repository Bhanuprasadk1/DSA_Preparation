class Stack:
    def __init__(self):
        self.stack = []
        self.min = float('inf')

    def push(self, value):
        self.stack.append(value)
        if value < self.min:
            self.min = value
    def removeItem(self):
        if len(self.stack) == 0:
            return
        return self.stack.pop()
    def checkImpty(self):
        if self.stack:
            print("not empty")
        else:
            print("not empty")

    def peek(self):
        if len(self.stack) == 0:
            return
        print(self.stack[-1])

    def reverseString(self, value):
        rev = ""
        for i in value:
            self.push(i)
        while self.stack:
            p = self.removeItem()
            rev = rev + p 
        print(rev)

    def balancedParanthesis(self, value):
        pairs = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        for i in value:
            if i in '({[':
                self.push(i)

            elif i in ')}]':
                if not self.stack:
                    print("Not balanced")
                    return

                if self.stack[-1] == pairs[i]:
                    self.removeItem()
                else:
                    print("Not balanced")
                    return 

        print("Balanced")
        return

    def removeAdjacent(self, value):
        for i in value:
            if len(self.stack) == 0:
                self.push(i)
            else:
                if len(self.stack) > 0:
                    if i == self.stack[-1]:
                        self.removeItem()
                    else:
                        self.push(i)
        print("".join(self.stack))

    def nextGreaterElement(self, arr):
        for i in range(len(arr)):
            for j in range(i+1, len(arr)):
                if arr[j] < arr[i]:
                    self.push(arr[j])
                    break
            else:
                self.push(-1)
        print(self.stack)

    def evaluatePostfix(self, exp):
        self.stack = []

        operations = {
            '+': lambda a,b: a+b,
            '-': lambda a,b: a-b,
            '*': lambda a,b: a*b,
            '/': lambda a,b: a/b,
            '//': lambda a,b: a//b,
            '**': lambda a,b: a**b,
            '%': lambda a,b: a%b,
        }

        for i in exp:
            if i not in operations:
                self.push(int(i))
            else:
                b = self.removeItem()
                a = self.removeItem()

                self.push(operations[i](a, b))

        return self.removeItem()

    def infixToPostfixExp(self, value):
        self.stack = []
        output = ""

        precedence = {
            '+': 1,
            '-': 1,
            '*': 2,
            '/': 2,
            '^': 3
        }

        for i in value:

            if i.isalnum():
                output += i

            elif i == '(':
                self.push(i)

            elif i == ')':
                while self.stack and self.stack[-1] != '(':
                    output += self.removeItem()

                if self.stack:
                    self.removeItem()  # Remove '('

            else:
                while (self.stack and self.stack[-1] != '(' and (precedence[self.stack[-1]] > precedence[i] or (precedence[self.stack[-1]] == precedence[i] and i != '^'))):
                    output += self.removeItem()

                self.push(i)

        while self.stack:
            output += self.removeItem()

        return output

    def stockSpanProblem(self, arr):
        stock = []
        for i in range(len(arr)):
            if i == 0:
                stock.append(1)
            else:
                k = 1
                for j in range(i-1,-1,-1):
                    if arr[j] <= arr[i]:
                        k += 1
                    else:
                        break
                stock.append(k)
        print(stock)

    def getMin(self):
        print(self.min)



s = Stack()

s.push(10)
s.push(5)
s.push(1)

s.getMin()