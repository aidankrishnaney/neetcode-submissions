# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        diff = True 

        def depth(root):
            nonlocal diff
            if not root: 
                return 0 
            
            L = depth(root.left)
            R = depth(root.right)

            if (abs(L - R) > 1): 
                diff = False 

            return 1 + max(L, R)
        
        depth(root)

        return diff 