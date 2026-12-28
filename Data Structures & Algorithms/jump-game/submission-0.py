class Solution:
    def canJump(self, nums: List[int]) -> bool:
        cur_pos = len(nums) - 1

        for i in reversed(range(len(nums))):
            if cur_pos - nums[i] - i <= 0:
                cur_pos = i


        return(cur_pos == 0) 


#general idea: start from last index and go backwards, every time we come across a jump that can make it to the last index, we can make that the current position. 
