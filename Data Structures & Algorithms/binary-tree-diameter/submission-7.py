class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        maxs = 0

      

        if root is None:
            return 0 


        def helper(root):
            nonlocal maxs 
            if root is None:
                return 0 
            left = helper(root.left)
            right = helper(root.right)

            maxs = max(left+right,maxs)

            return 1 + max(left,right)

        helper(root)
        return maxs
          
     

        

        

       

        return max(lh+rh ,self.diameterOfBinaryTree(root.left), self.diameterOfBinaryTree(root.right))

        

        

        