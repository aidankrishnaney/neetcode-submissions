# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        list_1_cur = list1
        list_2_cur = list2

        toReturn = None 

        if list1 == None and list2 == None: 
            return None
        elif list1 == None: 
            return list2
        elif list2 == None: 
            return list1
        elif list1.val <= list2.val: 
            toReturn  = list1
            list_1_cur = list_1_cur.next 
        else: 
            toReturn = list2
            list_2_cur = list_2_cur.next 
        
        front = toReturn 
        nextNode = None

        while (list_1_cur != None) or (list_2_cur != None):
            if list_2_cur == None: 
                front.next = list_1_cur
                return toReturn 
            elif list_1_cur == None: 
                front.next = list_2_cur 
                return toReturn 
            else: 
                if list_1_cur.val <= list_2_cur.val:
                    nextNode = list_1_cur
                    front.next = nextNode 
                    front = nextNode
                    list_1_cur = list_1_cur.next 
                else: 
                    nextNode = list_2_cur
                    front.next = nextNode 
                    front = nextNode
                    list_2_cur = list_2_cur.next 
        return toReturn 


                    
            
        