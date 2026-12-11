# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        tmp = None 
        position = head
        lenght = 0

        while position: 
            lenght += 1
            position = position.next 
        index = lenght - n

        if index == 0: 
            return head.next

        tail = head
        j = 0
        while tail and j < index - 1:
            tail = tail.next 
            j += 1 

        tail.next = tail.next.next 

        return head

