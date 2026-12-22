class Node:
    def __init__(self, val=0, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next

class MyLinkedList:

    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def get(self, index: int) -> int:
        curr = self.head
        if curr is None:
            return -1
        while index > 0 and curr:
            curr = curr.next
            index -=1
        if curr is None:
            return -1
        else:
            return curr.val

    def addAtHead(self, val: int) -> None:
        node = Node(val, None, None)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            tmp = self.head
            tmp.prev = node
            node.next = tmp

            # set head
            self.head = node
        self.length += 1


    def addAtTail(self, val: int) -> None:
        node = Node(val, None, None)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            tmp = self.tail
            tmp.next = node
            node.prev = tmp

            self.tail = node
        self.length += 1

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0 or index > self.length:
            return
        if index == 0:
            self.addAtHead(val)
            return
        if index == self.length:
            self.addAtTail(val)
            return

        curr = self.head
        while index > 0 and curr:
            curr = curr.next
            index -= 1
        
        node = Node(val, curr.prev, curr)
        tmp = curr.prev
        curr.prev = node
        tmp.next = node
        self.length += 1

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.length:
            return
        if index == 0:
            next = self.head.next
            if next is not None:
                next.prev = None
            else:
                self.tail = None

            self.head = next
            self.length -= 1
            return 
        if index == self.length - 1:
            prev = self.tail.prev
            if prev is not None:
                prev.next = None
            else:
                self.head = None
            self.tail = prev
            self.length -= 1
            return

        curr = self.head
        while index > 0 and curr:
            curr = curr.next
            index -= 1
        
        prev = curr.prev
        next = curr.next
        prev.next = next
        if next is not None:
            next.prev = prev
        self.length -= 1
