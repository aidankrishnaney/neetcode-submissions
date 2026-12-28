# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        if head.next == None:
            return None 

        rev = self.reverseLinkedList(head)

        if n == 1: 
            return self.reverseLinkedList(rev.next)

        dummy = ListNode(0, rev)
        prev = dummy 
        cur = rev
        next_node = cur.next 

        for _ in range(n - 1): 
            prev = cur 
            cur = next_node 
            next_node = cur.next
        
        prev.next = next_node

        return self.reverseLinkedList(dummy.next)

    
    def reverseLinkedList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = head
        cur = head.next 
        next_node = None
        head.next = None

        while cur != None: 
            next_node = cur.next
            cur.next = prev 
            prev = cur 
            cur = next_node 
        
        return prev 


