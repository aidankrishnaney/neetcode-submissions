class Solution:
    def search(self, nums: List[int], target: int) -> int:
        R = len(nums) - 1
        L = 0 

        while L <= R:
            mid = (L + R) // 2 
            if target == nums[mid]: 
                return mid
            elif target > nums[mid]:
                L = mid + 1
            else:
                R = mid - 1

        return -1
            