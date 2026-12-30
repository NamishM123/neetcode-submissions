# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
  

    def goodNodes(self, root: TreeNode) -> int:

        count  = 0 

        def helper(root,maxv):
            nonlocal count 
            if root is None:
                return 
            if root.val >= maxv:
                count +=1 
                maxv = root.val
                helper(root.left,maxv)
                helper(root.right,maxv)

            else:
                helper(root.left,maxv)
                helper(root.right,maxv)

        helper(root,root.val)

        return count 


       

        







        

        