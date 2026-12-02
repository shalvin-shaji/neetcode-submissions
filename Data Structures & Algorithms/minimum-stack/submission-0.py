class MinStack:
    def __init__(self):
        self.stack = []
        self.min_values = []

    def push(self, val: int) -> None:
        if len(self.stack) == 0:
            self.min_values.append(val)
        else:
            self.min_values.append(min(self.min_values[-1], val))
        self.stack.append(val)

    def pop(self) -> None:
        if self.stack:
            self.stack.pop()
            self.min_values.pop()
        
    def top(self) -> int:
        if len(self.stack) == 0:
            return None
        return self.stack[-1]
        

    def getMin(self) -> int:
        if len(self.min_values) == 0:
            return None
        return self.min_values[-1]
        
