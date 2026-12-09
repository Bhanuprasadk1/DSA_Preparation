class Node:

    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:

    def __init__(self):
        self.head = None
        self.tail = None
        self.index = 0

    def insertLast(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
            self.index += 1
        else:
            self.tail.next = node
            self.tail = node
            self.tail.next = self.head
            self.index += 1

    def insertFirst(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
            self.index += 1
        else:
            node.next = self.head
            self.head = node
            self.tail.next = node
            self.index += 1

    def randomInsert(self, index, value):
        node = Node(value)
        if index == 1:
            if self.head is None:
                self.head = node 
                self.tail = node
                self.index += 1
            else:
                node.next = self.head
                self.head = node
                self.tail.next = node
                self.index += 1
        elif self.index + 1 == index:
            self.tail.next = node
            self.tail = node
            self.tail.next = self.head
            self.index += 1
        elif index == 0:
            print("Element can't be inserted at the index 0")
        elif index > self.index + 1:
            print("Element can't be inserted at the specified index")
        else:
            temp = self.head
            while index - 2:
                temp = temp.next
                index -= 1
            node.next = temp.next 
            temp.next = node
            self.index += 1

    def deleteFirst(self):
        if self.head is None:
            print("Node can't be deleted from the empty list")
        elif self.head.next is None:
            self.head = None
            self.tail = None
            self.index -= 1
        else:
            temp = self.head
            self.head = self.head.next
            temp.next = None
            self.tail.next = self.head
            self.index -= 1

    def deleteLast(self):
        if self.head is None:
            print("Element can't be deleted from the empty list")
        elif self.head.next is None:
            self.head = None
            self.tail = None
            self.index -= 1
        else:
            temp = self.head
            while temp.next is not self.tail:
                temp = temp.next 
            self.tail.next = None
            self.tail = temp
            self.tail.next = self.head
            self.index -= 1

    def deleteRandom(self, index):
        if self.head is None:
            print("Node can't be deleted from the empty list")
        elif index == 0 or index > self.index:
            print("Element can be deleted at the specified index")
        elif index == 1:
            if self.head.next is None:
                self.head = None
                self.tail = None
                self.index -= 1
            else:
                temp = self.head
                self.head = self.head.next
                temp.next = None
                self.tail.next = self.head
                self.index -= 1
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
            temp2.next = None

    # def findCycle(self):
    #     if self.head is None:
    #         print("Empty List")
    #         return
    #     else:
    #         n = []
    #         temp = self.head
    #         while temp is not None:
    #             if temp not in n:
    #                 n.append(temp)
    #                 temp = temp.next
    #             else:
    #                 print("Cycle detected")
    #                 return
    #         print("Not detected")
    #         return

    def findCycle(self):
        if self.head is None:
            print("Empty List")
            return

        slow = self.head
        fast = self.head

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

            if slow is fast:
                print("Cycle detected")
                return

        print("No cycle detected")
        
    def listData(self):
        data = ""
        if self.head is None:
            print("Empty Linked List")
        elif self.head.next == None:
            data += f'{self.head.value} --> None'
            return data
        else:
            data = f'{self.head.value} -->'
            temp = self.head.next
            while temp is not self.head:
                data += f' {temp.value} -->'
                temp = temp.next
            return data
        

link = LinkedList()
link.insertLast(5)
link.insertLast(10)
link.insertLast(20)
link.insertLast(30)
link.insertLast(15)
link.findCycle()
print(link.listData())


    
