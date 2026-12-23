class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict1 = {}
        for c in s:
            if c not in dict1:
                dict1[c] = 1 
            else:
                dict1[c] +=1 
        print(dict1)
        for d in t:
            if d in dict1:
                dict1[d] -=1 
            else:
                dict1[d] = 6 
                pass
                
        print(dict1)
        
        for val in dict1.values():
            if val!= 0:
                return False 
        return True 

            
            
        
        
        