class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        maxs = True

      

        def helper(root):
            nonlocal maxs
            if root is None:
                return 0 

            left =   helper(root.left)  
            right =   helper(root.right) 

            if abs(right-left) > 1:
                maxs = False 


            return 1 + max(left,right)

        helper(root)
        return maxs

            

        

        


        



