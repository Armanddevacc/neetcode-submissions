class MinStack:

    def __init__(self):
        self.stack = []
        self.stack_min = [math.inf]

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.stack_min[-1] >= val : self.stack_min.append(val)

    def pop(self) -> None:
        val = self.stack.pop()
        if self.stack_min[-1] == val : self.stack_min.pop()


    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.stack_min[-1]
        
