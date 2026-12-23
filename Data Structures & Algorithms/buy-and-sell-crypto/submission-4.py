class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cur_max = 0 
        if len(prices) < 2: 
            return 0 
        left = 0 
        right = 1 

        while (right < len(prices)) and (left < right):
            if prices[right] - prices[left] > cur_max: 
                cur_max = prices[right] - prices[left] 
            
            if prices[right] < prices[left]:
                left = right
            
            right += 1

        return cur_max




        
