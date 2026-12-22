class Node:

    def __init__(self, val=None, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next


class BrowserHistory:

    def __init__(self, homepage: str):
        self.head = Node()
        self.curr_index = 0
        self.length = 0

        self.add_at_tail(homepage)
        self.curr_index += 1
        self.length += 1

        
    def add_at_tail(self, val):
        curr = Node(val, self.head, None)
        self.head.next = curr

        # move to curr
        self.head = self.head.next
        

    def visit(self, url: str) -> None:
        self.add_at_tail(url)
        self.curr_index += 1
        self.length = self.curr_index

    def back(self, steps: int) -> str:
        if steps >= self.curr_index:
            steps = self.curr_index - 1
        
        while steps > 0:
            self.head = self.head.prev
            self.curr_index -= 1
            steps -= 1

        return self.head.val
        

    def forward(self, steps: int) -> str:
        if steps > self.length - self.curr_index:
            steps = self.length - self.curr_index

        while steps > 0:
            self.head = self.head.next
            self.curr_index += 1
            steps -= 1

        return self.head.val


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)