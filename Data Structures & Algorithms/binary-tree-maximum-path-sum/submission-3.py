# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        sumMax = float('-inf')

        def helper(node):
            nonlocal sumMax
            if node is None:
                return 0
            
            left = helper(node.left)
            right = helper(node.right)
            
            sumTest = node.val + max(0, left) + max(0, right)
            sumMax = max(sumMax, sumTest)
            return node.val + max(0, left, right)
        out = helper(root)
        return sumMax
