class Solution:

    def encode(self, strs: List[str]) -> str:
        res1 = ""
        for word in strs:
            length  = len(word)
            res1 += str(length)
            res1 += "#"
            res1 += word 
        print(res1)
        return res1
            


    def decode(self, s: str) -> List[str]:
        arr = []
        i = 0
        j = 0
        length = len(s)

        while j < length:
            if s[j] == "#":
                n = int(s[i:j])
                arr.append(s[j + 1:j + 1 + n])

                i = j + 1 + n
                j = i
            else:
                j += 1

        return arr







