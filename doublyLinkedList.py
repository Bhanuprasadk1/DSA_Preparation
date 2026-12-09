
class Node:
    def __init__(self, value):
        self.prev = None
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def insertFirst(self, value):
        node = Node(value)

        if self.head is None:
            self.head = node
            self.tail = node
        else:
            node.next = self.head
            self.head.prev = node
            self.head = node

        self.length += 1

    def insertLast(self, value):
        node = Node(value)

        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node

        self.length += 1

    def insertRandom(self, index, value):
        node = Node(value)

        if index < 1 or index > self.length + 1:
            print("Node can't be inserted at the specified index")

        elif index == 1:
            if self.head is None:
                self.head = node
                self.tail = node
            else:
                node.next = self.head
                self.head.prev = node
                self.head = node

            self.length += 1

        elif index == self.length + 1:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
            self.length += 1

        else:
            temp = self.head

            while index - 2:
                temp = temp.next
                index -= 1

            node.next = temp.next
            temp.next.prev = node
            temp.next = node
            node.prev = temp

            self.length += 1

    def deleteFirst(self):
        if self.head is None:
            print("Already empty list")

        elif self.length == 1:
            self.head = None
            self.tail = None
            self.length -= 1

        else:
            temp = self.head
            self.head = self.head.next
            self.head.prev = None
            temp.next = None
            self.length -= 1

    def deleteLast(self):
        if self.head is None:
            print("List is already empty")

        elif self.length == 1:
            self.head = None
            self.tail = None
            self.length -= 1

        else:
            temp = self.tail.prev
            temp.next = None
            self.tail.prev = None
            self.tail = temp
            self.length -= 1

    def randomDelete(self, index):
        if self.length == 0:
            print("Already empty list")

        elif index < 1 or index > self.length:
            print("Node can't be deleted at the specified index")

        elif index == 1:
            if self.length == 1:
                self.head = None
                self.tail = None
                self.length -= 1
            else:
                temp = self.head
                self.head = self.head.next
                temp.next = None
                self.head.prev = None
                self.length -= 1

        else:
            temp1 = self.head
            temp2 = self.head.next

            while index - 2:
                temp1 = temp1.next
                temp2 = temp2.next
                index -= 1

            temp1.next = temp2.next

            if temp2 == self.tail:
                self.tail = temp1
            else:
                temp2.next.prev = temp1

            temp2.next = None
            temp2.prev = None

            self.length -= 1

    def listData(self):
        if self.length == 0:
            return "Empty list"

        data = ""
        temp = self.head

        while temp is not None:
            data += f' {temp.value} -->'
            temp = temp.next

        return data + "None"

    def dataInReverse(self):
        if self.length == 0:
            return "Empty List"

        data = ""
        temp = self.tail

        while temp is not None:
            data += f' {temp.value} -->'
            temp = temp.prev

        return data + "None"


link = LinkedList()

link.insertLast(5)
link.insertFirst(10)
link.insertFirst(20)
link.insertFirst(30)
link.insertLast(40)
link.insertRandom(5, 100)

link.randomDelete(1)


print(link.dataInReverse())
print(link.listData())
