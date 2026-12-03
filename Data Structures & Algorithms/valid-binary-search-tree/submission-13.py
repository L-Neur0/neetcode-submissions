# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.isValidSubTree(root.left, float('-inf'), root.val) and self.isValidSubTree(root.right, root.val,  float('+inf'))

        
    def isValidSubTree(self, node, minleft, maxright): 
        if node == None:
            return True
        
        if node.val < maxright and node.val > minleft:
            return self.isValidSubTree(node.left, minleft, node.val) and self.isValidSubTree(node.right, node.val, maxright)
        else: 
            return False 
        