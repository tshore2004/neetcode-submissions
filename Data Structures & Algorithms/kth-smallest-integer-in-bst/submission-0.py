# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.count = 0
        self.kSmallest = None
        def small(node):
            if node is None:
                return
            if self.kSmallest is None:
                small(node.left)
            if self.kSmallest is None:
                self.count+=1
                if self.count == k:
                    self.kSmallest = node.val
            if self.kSmallest is None:
                small(node.right)
        small(root)
        return self.kSmallest
           
                


            