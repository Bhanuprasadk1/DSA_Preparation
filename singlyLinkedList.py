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
            self.index += 1

    def insertRandom(self, index, value):
        node = Node(value)
        if index == 1:
            node.next = self.head
            self.head = node
            self.index += 1
        elif self.index + 1 == index:
            self.tail.next = node
            self.tail = node
            self.index += 1
        elif index > self.index + 1:
            print("value can't be inserted at the specified index")
        else:
            temp = self.head
            ind = index
            while ind - 2:
                temp = temp.next
                ind -= 1
            node.next = temp.next
            temp.next = node
            self.index += 1

    def deleteLast(self):
        if self.head is None:
            print("Node can't be deleted from the empty list")
        elif self.head.next is None:
            self.head = None
            self.tail = None
            self.index -= 1
        else:
            temp = self.head
            while temp.next is not None:
                temp = temp.next
            self.tail = temp
            temp.next = None
            self.index -= 1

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
            self.index -= 1

    def randomDelete(self, index):
        if self.head is None:
            print("Node can't be deleted from the empty list")
        elif self.index + 1 == index or index == 0:
            print("Node can't be deleted at the specified index")
        elif index == 1:
            if self.head.next is None:
                self.head = None
                self.tail = None
                self.index -= 1
            else:
                temp = self.head
                self.head = self.head.next
                temp.next = None
                self.index -= 1
        else:
            ind = index - 2
            temp1 = self.head
            temp2 = self.head.next
            while ind:
                temp1 = temp1.next
                temp2 = temp2.next
                ind -= 1
            temp1.next = temp2.next
            temp2.next = None

    def reverseList(self):
        if self.head is None:
            print("Linked list is empty")
        else:
            prev = None
            current = self.head
            self.tail = self.head
            while current:
                next_node = current.next
                current.next = prev
                prev = current
                current = next_node
            self.head = prev

    def findMiddleNode(self):
        if self.head is None:
            print("Empty list")
        else:
            slow = self.head
            fast = self.head
            while fast and fast.next:
                slow = slow.next
                fast = fast.next.next
            if slow:
                print(slow.value)
            else:
                print('None')

    def findNthNode(self, index):
        if self.head is None or index <= 0:
            return None
        first = self.head
        second = self.head
        while index:
            if first is None:
                print('None')
                return
            first = first.next
            index -= 1
        while first is not None:
            first = first.next
            second = second.next
        print(second.value)

    def removeDuplicates(self):
        if self.head is None:
            print("Empty list")
            return
        else:
            k = []
            temp1 = self.head
            temp2 = None
            while temp1:
                if temp1.value not in k:
                    k.append(temp1.value)
                    temp2 = temp1
                    temp1 = temp1.next
                else:
                    temp2.next = temp1.next
                    if temp1 == self.tail:
                        self.tail = temp2
                    temp1 = temp2.next
                    self.index -= 1


    def mergeList(self, list1, list2):

        if list1.head is None:
            self.head = list2.head
            self.tail = list2.tail
            self.index = list2.index
            return

        if list2.head is None:
            self.head = list1.head
            self.tail = list1.tail
            self.index = list1.index
            return

        temp1 = list1.head
        temp2 = list2.head

        # Select the first node
        if temp1.value <= temp2.value:
            self.head = temp1
            temp1 = temp1.next
        else:
            self.head = temp2
            temp2 = temp2.next

        current = self.head

        # Merge both lists
        while temp1 is not None and temp2 is not None:

            if temp1.value <= temp2.value:
                current.next = temp1
                temp1 = temp1.next
            else:
                current.next = temp2
                temp2 = temp2.next

            current = current.next

        # Attach remaining nodes
        if temp1 is not None:
            current.next = temp1
            self.tail = list1.tail
        else:
            current.next = temp2
            self.tail = list2.tail

        self.index = list1.index + list2.index

    def removeNthNode(self, index):

        if index <= 0 or index > self.index:
            print("Node can't be deleted at the specified index")
            return

        temp1 = self.head
        temp2 = self.head
        prev = None

        while index > 1:
            temp1 = temp1.next
            index -= 1

        while temp1.next:
            prev = temp2
            temp1 = temp1.next
            temp2 = temp2.next

        if prev is None:
            self.head = temp2.next
        else:
            prev.next = temp2.next

        if temp2 == self.tail:
            self.tail = prev

        temp2.next = None
        self.index -= 1

        if self.head is None:
            self.tail = None



    def listData(self):
        data = ""
        temp = self.head
        while temp is not None:
            data = data + f'{temp.value} -->'
            temp = temp.next
        data += ' None'
        return data

    def checkPalindrome(self):
        forward = self.listData()
        self.reverseList()
        reverse = self.listData()
        self.reverseList()
        if forward == reverse:
            print("Palindrome")
            return
        else:
            print("Not Palindrome")

    def interConnection(self, link1, link2):

        first = link1.head
        second = link2.head

        while first is not second:

            if first is None:
                first = link2.head
            else:
                first = first.next

            if second is None:
                second = link1.head
            else:
                second = second.next

        if first is not None:
            print("Intersection found:", first.value)
            return first

        print("No Intersection")
        return None

    def findCycleStart(self):
        if self.head is None:
            print("No Cycle Found")
            return
        else:
            slow = self.head
            fast = self.head
            while fast and fast.next:
                slow = slow.next
                fast = fast.next.next
                if slow == fast:
                    slow = self.head
                    while slow != fast:
                        slow = slow.next
                        fast = fast.next
                    print("Cycle starts at:", slow.value)
                    return slow
                print("No Cycle Found")
                return

    def removeCycle(self):
        if self.head is None:
            print("No Cycle Found")
            return
        else:
            slow = self.head
            fast = self.head
            while fast and fast.next:
                slow = slow.next
                fast = fast.next.next
                if slow == fast:
                    slow = self.head
                    prev = None
                    while slow != fast:
                        slow = slow.next
                        prev = fast
                        fast = fast.next
                    prev.next = None
                    print("Cycle removed from "+ str(prev.value))
                print("No Cycle Found")
                return

    def rotateListByKPositions(self, k):
        if k > self.index or k <= 0:
            print("Can't rotate")
            return
        elif k == self.index:
            return
        else:
            temp = self.head
            for i in range(self.index - k -1):
                temp = temp.next 
            newNode = temp.next
            startNode = temp.next
            temp.next = None
            self.tail = temp
            while newNode.next is not None:
                newNode = newNode.next
            newNode.next = self.head 
            self.head = startNode


    def swapPairs(self):
        if self.index <= 1:
            return

        elif self.index == 2:
            self.tail.next = self.head
            self.head = self.tail
            self.tail = self.head.next
            self.tail.next = None
            return

        else:
            k = self.index // 2
            temp1 = self.head
            temp2 = self.head.next
            prev = None

            for i in range(k):
                temp1.next = temp2.next
                temp2.next = temp1

                if prev is None:
                    self.head = temp2
                else:
                    prev.next = temp2

                prev = temp1

                if i != k - 1:
                    temp1 = temp1.next
                    temp2 = temp1.next

            self.tail = prev
            self.tail.next = None
            return







link = LinkedList()
link.insertLast(5)
link.insertLast(10)
link.insertLast(15)
# link.insertLast(20)
link.insertLast(25)
link.swapPairs()
print(link.listData())        
        