class Solution:
    def isPalindrome(self, s: str) -> bool:
        word = ""
        for n in s:
            if n.isalnum():
                word+= n.lower()
        if word == word[::-1]:
            return True 
        else:
            return False 





       