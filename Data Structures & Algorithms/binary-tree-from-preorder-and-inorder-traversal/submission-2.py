# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not preorder or not inorder:
            return
        pre_idx = 0        
        dictIdx = {val: idx for idx, val in enumerate(inorder)}

        def helper(in_left, in_right):
            nonlocal pre_idx
            if in_left>in_right:
                return None
            root_val = preorder[pre_idx]
            pre_idx += 1
            node = TreeNode(root_val)
            mid = dictIdx[root_val]
            node.left = helper(in_left, mid - 1)
            node.right = helper(mid+1, in_right)
            return node
        node = helper(0, len(inorder)-1)
        
        return node