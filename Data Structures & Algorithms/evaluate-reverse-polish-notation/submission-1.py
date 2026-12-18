class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for elem in tokens: 
            if elem == '+':
                stack[-2] = stack[-1] + stack[-2]
                stack.pop()
            elif elem == '-':
                stack[-2] = stack[-2] - stack[-1]
                stack.pop()
            elif elem == '*':
                stack[-2] = stack[-2] * stack[-1]
                stack.pop()
            elif elem == '/':
                stack[-2] = int(stack[-2] / stack[-1])
                stack.pop()
            else:
                stack.append(int(elem))
        
        return stack[-1]
