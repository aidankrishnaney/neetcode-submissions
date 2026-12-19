# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        my_set = set() 

        cur = head 
        nextNode = None 

        while cur != None: 
            if cur in my_set: 
                return True
            else: 
                my_set.add(cur)
                nextNode = cur.next 
                cur = nextNode 
        
        return False
