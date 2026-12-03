# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        res = [] 
        # breadth first search 
        q = deque() 
        q.append(root)
        len_level = len(q)

        while q: 
            level = []
            for i in range(len_level):
                node = q.popleft()
                if node:
                    level.append(node.val)
                    if node.left: 
                        q.append(node.left)
                    if node.right:
                        q.append(node.right)
            len_level = len(q)
            res.append(level)
            
        return res