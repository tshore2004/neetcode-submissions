# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if root is None:
            return 0
        maxR = root.val
        node = root
        count = 0
        if node.val >= maxR:
            count += 1
        
        newMax = max(maxR, node.val) 
        def dfs(node, maxR) -> int:
            total = 0
            if node is None:
                return 0
            if node.val >= maxR:
                total += 1
            nextMax = max(maxR, node.val) 
            total += dfs(node.right, nextMax)
            total += dfs(node.left, nextMax)
            return total

        count += dfs(node.right, newMax)
        count += dfs(node.left, newMax)
        return count