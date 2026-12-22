class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if len(nums) < 3: 
            return []
        nums.sort()

        toReturn = []

        for i in range(0, len(nums)):
            left = i + 1 
            right = len(nums) - 1 
            while left < right: 
                cur = nums[i] + nums[left] + nums[right]
                toAdd = [nums[i], nums[left], nums[right]]
                if (cur == 0) and (toAdd not in toReturn) :
                    toReturn.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                elif cur < 0: 
                    left += 1
                else: 
                    right -= 1
        
        return toReturn 
            
                
            
            

        