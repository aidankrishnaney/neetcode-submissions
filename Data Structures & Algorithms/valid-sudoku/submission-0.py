class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        return (self.checkRows(board)) and (self.checkCols(board)) and (self.checkBoxes(board))

    def checkRows(self, board: List[List[str]]) -> bool: 
        nums = set(['1','2','3','4','5','6','7','8','9'])
        for row in board: 
            seen = []
            for elem in row: 
                if (elem in nums) and (elem in seen):
                    return False
                elif elem in nums: 
                    seen.append(elem)
        return True

    def checkCols(self, board: List[List[str]]) -> bool: 
        nums = set(['1','2','3','4','5','6','7','8','9'])
        for i in range(0, 9):
            seen = []
            for j in range(0, 9):
                cur = board[j][i]
                if (cur in nums) and (cur in seen):
                    return False
                elif cur in nums: 
                    seen.append(cur)
        return True


    def checkBoxes(self, board: List[List[str]]) -> bool: 
        nums = set(['1','2','3','4','5','6','7','8','9'])
        
        for a in range (0, 3):
            for b in range (0,3):
                seen = []
                for i in range (0,3):
                    for j in range(0,3):
                        cur = board[a * 3 + i][b * 3 + j]
                        if (cur in nums) and (cur in seen):
                            return False
                        elif cur in nums: 
                            seen.append(cur)
        
        return True


        return True


            