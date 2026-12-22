class MinStack:
    # 5,0,2,4
    # 1; 1; 
    # [{5:5}, {0:0}, {2:0}, {4:0}]
    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        min_val = val
        if self.stack:
            min_val = min(self.stack[-1][1], val)
        self.stack.append([val, min_val])

    def pop(self) -> None:
        self.stack.pop()


    def top(self) -> int:
        return self.stack[-1][0]


    def getMin(self) -> int:
        return self.stack[-1][1]
