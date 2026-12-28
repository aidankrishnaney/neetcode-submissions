# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None: 
        if head.next == None: 
            return None
    
        length = self.countLength(head)
        list1 = head 
        temp = self.findBackList(head, length)
        list2 = self.reverseLinkedList(temp)

        self.weaveLists(list1, list2)

        return None
        
    
    def weaveLists(self, head1: Optional[ListNode], head2: Optional[ListNode]) -> None:
        
        cur1 = head1 
        cur2 = head2 

        next_node1 = None
        next_node2 = None

        while cur1 != None and cur2 != None : 
            next_node1 = cur1.next 
            next_node2 = cur2.next 

            cur1.next = cur2 
            cur2.next = next_node1 

            cur1 = next_node1 
            cur2 = next_node2 

            
        
        return None


    def reverseLinkedList(self, head: Optional[ListNode]) -> Optional[ListNode]: 
        
        prev = head 
        cur = head.next 
        next_node = None 
        prev.next = None

        while cur != None: 
            next_node = cur.next 
            cur.next = prev 
            prev = cur 
            cur = next_node
        
        return prev
            
        


    def findBackList(self, head: Optional[ListNode], length: int) -> Optional[ListNode]:
        prev = None 
        to_return = head
        next_node = None
        for _ in range((length + 1) // 2):
            prev = to_return
            next_node = to_return.next 
            to_return = next_node
        
        prev.next = None 
        return to_return
        
    def countLength(self, head: Optional[ListNode]) -> int: 
        counter = 1
        cur = head 
        while cur.next!= None: 
            counter += 1
            cur = cur.next 
    
        return counter



