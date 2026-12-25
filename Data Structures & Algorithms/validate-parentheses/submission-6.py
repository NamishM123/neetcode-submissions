class Solution:
    def isValid(self, s: str) -> bool:
        dict1 = { ')':'(' , ']': '[' , '}': '{'}
        stk = []
        for b in s:
            if stk and b in dict1:
                if stk[-1] == dict1[b]:
                    stk.pop()
                else:
                    return False 
            else:
                stk.append(b)
        if not stk:
            return True 
        else:
            return False 

