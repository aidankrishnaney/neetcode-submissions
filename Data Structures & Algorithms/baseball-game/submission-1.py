class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for index, value in enumerate(operations):
            if value == "D":
                stack.append(2 * stack[-1])
            elif value == "+":
                stack.append(stack[-1] + stack[-2])
            elif value == "C":
                stack.pop()
            else:
                stack.append(int(value))
        return sum(stack)

            