# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # lowest is always far left.
        stack = [] 
        curr = root 

        while stack or curr:
            while curr:
                # get minmum + save in stack 
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()
            k-=1 
            if k == 0:
                return curr.val
            curr = curr.right
