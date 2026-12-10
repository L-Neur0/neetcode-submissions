# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # 3 things to do
        # find mid
        # revrese the half
        # merge them in one. 
        r =  head 
        lenght = 0
        while r: 
            lenght += 1 
            r = r.next
        print(lenght)
        mid = head
        for i in range(((lenght)//2) - 1):
            mid = mid.next 
        print(mid.val)
        rev = mid.next 
        
        mid.next = None 
        tmp = None
        prev = None  
        # reverse
        while rev: 
            tmp = rev.next
            rev.next = prev 
            prev = rev
            rev = tmp 
        
        # merge: 
        dummy = ListNode()
        cur = head
        rev = prev
        while rev and cur:
            dummy.next = cur
            cur = cur.next 
            dummy = dummy.next
            dummy.next = rev 
            dummy = dummy.next 
            rev = rev.next 

        if not rev: 
            dummy.next = cur
        if not cur: 
            dummy.next = rev 

            



