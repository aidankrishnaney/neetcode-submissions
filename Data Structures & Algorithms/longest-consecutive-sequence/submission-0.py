class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0: 
            return 0 
    
        cur = 1 
        longest = 1 
        sorted_list = sorted(set(nums))
        prev = sorted_list[0]

        for i in range(1, len(sorted_list)):
            if sorted_list[i] == (prev + 1):
                cur += 1 
                longest = max(cur, longest)
            else: 
                cur = 1

            prev = sorted_list[i]
        
        return longest


        
