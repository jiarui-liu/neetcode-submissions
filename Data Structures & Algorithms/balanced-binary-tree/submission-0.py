# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def helper(self, root):
        if root is None:
            return 0, True

        # return height
        height_left, res_left = self.helper(root.left)
        height_right, res_right = self.helper(root.right)



        return max(height_left, height_right) + 1, (height_left >= height_right - 1 and height_left <= height_right + 1) and res_left and res_right
 
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        height, res = self.helper(root)
        return res