class Queue:
    def __init__(self):
        self.queue = []

    def enQueue(self, value):
        self.queue.insert(0, value)

    def deQueue(self):
        if not self.queue:
            print("Queue is empty")
            return

        return self.queue.pop()

    def peek(self):
        if not self.queue:
            print("Queue is empty")
            return

        print(self.queue[-1])

    def size(self):
        print(len(self.queue))

    def display(self):
        print(self.queue)

    def reverseQueue(self):
        rev = []
        if not self.queue:
            print("Queue is empty")
        else:
            for i in self.queue:
                rev.insert(0, i)
        self.queue = rev

    def reverseFirstKElementsinQueue(self, index):
        k = self.queue.copy()
        if index > len(self.queue):
            print("Index is out of range")

        else:
            for i in range(index):
                k[i] = self.queue[index-i-1]
            self.queue = k
            print(self.queue)

    def generateBinaryNumbers(self, n):
        k = []
        for i in range(1, n+1):
            p = ""
            
            while i > 0:
                p = str(i%2) + p
                i = i // 2
            k.append(p)
        print(k)

    def generateBinaryNumbersbyGPT(self, n):
        result = []

        if n <= 0:
            return result

        self.queue = ["1"]

        for i in range(n):
            value = self.deQueue()
            result.append(value)

            self.enQueue(value + "0")
            self.enQueue(value + "1")

        print(result)

    






        

q = Queue()
q.enQueue(10)
q.enQueue(20)
q.enQueue(30)
q.generateBinaryNumbers(100000)
