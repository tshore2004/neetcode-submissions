# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []
        if root.left is None and root.right is None:
            return [root.val]
        level = deque([root])
        res = []
        while level:
            level_len = len(level)
            for i in range(level_len):
                node = level.popleft()

                if node.left is not None:
                    level.append(node.left)
                if node.right is not None:
                    level.append(node.right)
                if i == level_len - 1:
                    res.append(node.val)
        return res