# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


# 5
# 3 9
# 1 4 8 12


#    9
#   8    12
# /...
#  3
# 1 4

class Solution:
    def helper(self, curr):
        if curr.left is None:
            return curr.right
        elif curr.right is None:
            return curr.left
        else:
            left = curr.left
            tmp = curr.right
            while tmp.left is not None:
                tmp = tmp.left
            tmp.left = left
            return curr.right

    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        
        curr = root
        if curr is None:
            return None
        
        if curr.val == key:
            return self.helper(curr)

        while curr is not None:
            if curr.val < key:
                if curr.right is not None and curr.right.val == key:
                    curr.right = self.helper(curr.right)
                    return root
                curr = curr.right

            elif curr.val > key:
                if curr.left is not None and curr.left.val == key:
                    curr.left = self.helper(curr.left)
                    return root
                curr = curr.left

        return root
