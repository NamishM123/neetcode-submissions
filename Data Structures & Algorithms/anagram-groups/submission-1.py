class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if strs ==  [""]:
            return [[""]]
        dict1 = {}

        for s in strs:
            
                w = "".join(sorted(s))
                if w not in dict1:
                    dict1[w] = []
                    dict1[w].append(s)
                else:
                    dict1[w].append(s)
        return list(dict1.values())


                
            
            

        