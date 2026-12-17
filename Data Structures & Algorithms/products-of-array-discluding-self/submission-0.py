class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total_prod = 1
        toReturn = [0] * len(nums)
        num_zeros = 0
        pos_zero = None
        for i in range(0, len(nums)): 
            if nums[i] != 0: 
                total_prod *= nums[i]
            else: 
                num_zeros += 1 
                pos_zero = i
        
        if num_zeros > 1: 
            return toReturn
        elif num_zeros == 1: 
            toReturn[pos_zero] = total_prod
            return toReturn

        toReturn = []   

        for num in nums:
            toReturn.append(int(total_prod/num))
        return toReturn

