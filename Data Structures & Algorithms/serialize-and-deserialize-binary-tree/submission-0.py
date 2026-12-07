# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        out = self.dfs(root)
        return out
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        tokens = data.split(',')
        val = iter(data.split(','))
        def undo(val: str):
            curr = next(val)
            if curr == '#':
                return None
            
            node = TreeNode(int(curr))
            node.left = undo(val)
            node.right = undo(val)
            return node
        node = undo(val)
        return node


    def dfs(self, node):
        if node is None:
            return '#'
        out = ''
        strl = self.dfs(node.left)
        strr = self.dfs(node.right)

        out = ",".join([str(node.val),strl,strr])
        return out