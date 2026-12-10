# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return

        # 1. Count nodes
        r = head
        length = 0
        while r:
            length += 1
            r = r.next

        # 2. Find middle and split
        mid = head
        for i in range((length - 1) // 2):
            mid = mid.next

        rev = mid.next
        mid.next = None

        # 3. Reverse second half
        prev = None
        while rev:
            tmp = rev.next
            rev.next = prev
            prev = rev
            rev = tmp

        # 4. Merge
        cur = head
        rev = prev

        while rev:
            tmp1 = cur.next
            tmp2 = rev.next

            cur.next = rev
            rev.next = tmp1

            cur = tmp1
            rev = tmp2