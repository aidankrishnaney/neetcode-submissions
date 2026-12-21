class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        sorted_pos, sorted_speed = zip(*sorted(zip(position, speed), reverse = True))

        for i in range(0, len(position)):
            if len(stack) == 0: 
                stack.append(i)
            else: 
            
                j = stack[-1]
                if ((target - sorted_pos[i]) / (sorted_speed)[i]) > ((target - sorted_pos[j]) / (sorted_speed)[j]):
                    stack.append(i) 

        return len(stack)

            

        