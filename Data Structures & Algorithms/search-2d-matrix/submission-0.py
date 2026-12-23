class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        sexy = len(matrix[0])
        L = 0
        R = sexy * len(matrix) - 1

        while L <= R: 
            mid = (L + R)//2 
            
           
            if matrix[mid // sexy][mid % sexy] == target: 
                return True 
            elif matrix[mid // sexy][mid % sexy] < target: 
                L = mid + 1
            else: 
                R = mid - 1
            
        return False