class MyStack:

    def __init__(self):
        # queue1 out [] in 1 2 3
        # queue2 []
        self.q1 = []
        self.q2 = []

    def push(self, x: int) -> None:
        self.q1.append(x)
        

    def pop(self) -> int:
        for i in range(len(self.q1)-1):
            self.q2.append(self.q1[i])
        

        tmp = self.q1[len(self.q1)-1]
        self.q1 = self.q2
        self.q2 = []
        return tmp

    def top(self) -> int:
        for i in range(len(self.q1)):
            self.q2.append(self.q1[i])
        

        tmp = self.q1[len(self.q1)-1]
        self.q1 = self.q2
        self.q2 = []
        return tmp

    def empty(self) -> bool:
        return len(self.q1) == 0


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()