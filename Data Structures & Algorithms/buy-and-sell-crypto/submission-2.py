class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mins = float('inf')
        diff = float('-inf')
        for num in prices:
            mins = min(num,mins)
            diff = max( (num - mins), diff)
        return diff




    

        



        