# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

    def helper(self, curr, val):

        if curr.val < val:
            if curr.right is None:
                curr.right = TreeNode(val, None, None)
            else:
                self.helper(curr.right, val)
        else:
            if curr.left is None:
                curr.left = TreeNode(val, None, None)
            else:
                self.helper(curr.left, val)

    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if root is None:
            return TreeNode(val, None, None)
        self.helper(root, val)
        return root