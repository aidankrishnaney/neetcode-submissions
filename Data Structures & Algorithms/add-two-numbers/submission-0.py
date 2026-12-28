# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        val_list_1 = self.sumList(l1)
        val_list_2 = self.sumList(l2)

        return self.decompValue(val_list_1 + val_list_2)

    def decompValue(self, num: int) -> Optional[ListNode]:
        temp = num
        
        head = ListNode(temp % 10)
        temp = temp // 10 
    
        prev = head
        cur = None 
        while temp != 0: 
            cur = ListNode(temp % 10)
            prev.next = cur 
            temp = temp // 10 
            prev = cur 
        
        return head 


    def sumList(self, head: Optional[ListNode]) -> int: 
        to_return = 0 
        counter = 1
        cur = head
        while cur != None: 
            to_return += (counter * cur.val) 
            counter *= 10 
            cur = cur.next
        
        return to_return 