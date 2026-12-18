class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [0]
        toReturn = [0] * len(temperatures)
        for i in range(1, len(temperatures)):
            while (len(stack) > 0) and (temperatures[i] > temperatures[stack[-1]]):
                toReturn[stack[-1]] = i - stack[-1]
                stack.pop()

            stack.append(i)
        return toReturn



        
