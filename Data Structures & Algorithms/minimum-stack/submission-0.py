class MinStack:

    def __init__(self):
        self.vals = []

    def push(self, val: int) -> None:
        self.vals.append(val)
        return None

    def pop(self) -> None:
        del self.vals[len(self.vals) - 1]
        return None 
    def top(self) -> int:
        return self.vals[-1]

    def getMin(self) -> int:
        return min(self.vals)
        
