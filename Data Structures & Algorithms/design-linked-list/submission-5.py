class Node:
    def __init__(self, val=0, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next

class MyLinkedList:

    def __init__(self):
        self.head = Node(0, None, None) # dummy head
        self.tail = Node(0, None, None) # dummy tail
        self.head.next = self.tail
        self.tail.prev = self.head
        self.length = 0
        

    def get(self, index: int) -> int:
        if index < 0 or index >= self.length:
            return -1
        
        curr = self.head.next
        while index > 0:
            curr = curr.next
            index -= 1
        
        return curr.val
        

    def addAtHead(self, val: int) -> None:
        prev = self.head
        next = self.head.next

        node = Node(val, prev, next)
        prev.next = node
        next.prev = node
        self.length += 1
        

    def addAtTail(self, val: int) -> None:
        prev = self.tail.prev
        next = self.tail

        node = Node(val, prev, next)
        prev.next = node
        next.prev = node
        self.length += 1
        

    def addAtIndex(self, index: int, val: int) -> None:
        
        if index < 0 or index > self.length:
            return

        curr = self.head
        while index >= 0:
            curr = curr.next
            index -= 1
        
        prev = curr.prev
        next = curr

        node = Node(val, prev, next)
        prev.next = node
        next.prev = node
        self.length += 1


    def deleteAtIndex(self, index: int) -> None:

        if index < 0 or index >= self.length:
            return

        curr = self.head
        while index >= 0:
            curr = curr.next
            index -= 1
        
        prev = curr.prev
        next = curr.next

        prev.next = next
        next.prev = prev
        self.length -= 1
        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)