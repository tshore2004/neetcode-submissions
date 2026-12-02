# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def valid(node, low, high) -> bool:
            if node is None:
                return True
            if not (low < node.val < high):
                return False
            left = valid(node.left, low, node.val)
            right = valid(node.right, node.val, high)
            return right and left
        low = float("-inf")
        high = float("inf")
        out = valid(root, low, high)

        return out