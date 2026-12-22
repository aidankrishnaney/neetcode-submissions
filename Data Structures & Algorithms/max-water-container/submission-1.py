class Solution:
    def maxArea(self, heights: List[int]) -> int:
        cur_max = 0
        right = len(heights) - 1
        left = 0 

        while right > left: 
            if min(heights[right], heights[left]) * (right - left) > cur_max: 
                cur_max = min(heights[right], heights[left]) * (right - left)
            if(heights[right] >= heights[left]):
                left += 1
            else:
                right -= 1 
        return cur_max