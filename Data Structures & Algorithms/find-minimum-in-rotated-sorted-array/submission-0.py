class Solution:
    def findMin(self, nums: List[int]) -> int:
        right = len(nums) - 1 
        left = 0 
        mid = (right + left)//2

        if nums[mid] > nums[right]:
            left = mid 
        else:
            right = mid

        while left +1  < right: 
            mid = (right + left) //2
            if nums[mid] > nums[right]: 
                left = mid
            else: 
                right = mid 
        
        return(min(nums[left], nums[right]))
