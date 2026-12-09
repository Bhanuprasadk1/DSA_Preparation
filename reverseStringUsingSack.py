class Stack:
    def __init__(self):
        self.stack = []

    def push(self, value):
        self.stack.append(value)

    def pop(self):
        if len(self.stack) == 0:
            return "Stack is empty"
        return self.stack.pop()

    def peek(self):
        if len(self.stack) == 0:
            return "Stack is empty"
        return self.stack[-1]

    def reverseString(self, string):
        n = ""
        for i in string:
            self.stack.append(i)
        while self.stack:
            n = n + self.stack.pop()
        return n


stack = Stack()

print(stack.reverseString("hello"))
print(stack.reverseString("Bhanu"))
print(stack.reverseString("12345"))