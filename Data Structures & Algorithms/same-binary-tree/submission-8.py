# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True 
        return self.isSameSubTree(p, q)
        
    def isSameSubTree(self, p, q):
        if not p and not q:
            return True 
        if (not p and q) or (not q and p):
            return False
        if p.val != q.val:
            return False 
        else:
            return self.isSameSubTree(p.left, q.left) and self.isSameSubTree(p.right, q.right)