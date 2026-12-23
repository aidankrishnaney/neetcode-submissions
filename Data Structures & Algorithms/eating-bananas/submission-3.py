class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1 
        right = max(piles)  
        cur_best = max(piles)

        while left <= right: 
            mid = (left + right) // 2
          
            if self.isPossible(piles,h,mid) and mid < cur_best:
                cur_best = mid
                right = mid - 1
                
            else: 
                left = mid + 1
      
        
        return cur_best 

    def isPossible(self, piles: List[int], h: int, rate: int) -> bool: 
        counter = 0
        for elem in piles: 
            counter += -(-elem // rate)

       
        return (counter <= h)
