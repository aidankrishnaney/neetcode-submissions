class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = self.findMin(nums)
        right = left + len(nums) - 1
        while right >= left :
            mid = ((right + left) //2) 
            if nums[mid %len(nums)] == target: 
                return (mid % len(nums))
            elif nums[mid % len(nums)] > target: 
                right = mid - 1 
            else: 
                left = mid + 1
        return -1 
        

         
         
    def findMin(self, nums: List[int]) -> int: 
        right = len(nums) - 1 
        left = 0 

        while right > left + 1: 
            mid = (left + right) // 2 
            if nums[mid] > nums[right]: 
                left = mid 
            else: 
                right = mid 

        if nums[right] > nums[left]: 
            return left
        else: 
            return right
         



