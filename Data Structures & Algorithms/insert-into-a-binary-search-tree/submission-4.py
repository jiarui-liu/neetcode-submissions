# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        curr = root
        while curr is not None:

            if curr.val < val:
                if curr.right is None:
                    curr.right = TreeNode(val, None, None)
                    return root
                curr = curr.right
            else:
                if curr.left is None:
                    curr.left = TreeNode(val, None, None)
                    return root
                curr = curr.left
        
        return TreeNode(val, None, None)
