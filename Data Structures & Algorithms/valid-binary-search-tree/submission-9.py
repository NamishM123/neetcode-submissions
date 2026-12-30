# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def helper(root, upper, lower):

            if root is None:
                return True

            if root is not None and not lower < root.val < upper:
                return False

            left = helper(root.left, root.val, lower)
            right = helper(root.right, upper, root.val)
            return left and right

        return helper(root, float("inf"), float("-inf"))