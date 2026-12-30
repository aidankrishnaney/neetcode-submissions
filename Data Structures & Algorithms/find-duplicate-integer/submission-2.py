class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        
        i = 1

        while i in range(1, len(nums) + 1): 
            cur_elem = nums[i - 1]
            if cur_elem == i: 
                i += 1
            else: 
                temp = nums[cur_elem - 1]
                if temp == cur_elem: 
                    return cur_elem
                
                nums[cur_elem - 1] = cur_elem 
                nums[i - 1] = temp 
            
        
        return 0

            

                
                