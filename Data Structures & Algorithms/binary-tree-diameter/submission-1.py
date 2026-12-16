# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        length = 0
       
        def dfs(node):
            nonlocal length
            if node is None:
                return 0
            left = dfs(node.left)
            right = dfs(node.right)
            length = max(length, left + right)
            return 1 + max(right,left)
        dfs(root)
        return length

        