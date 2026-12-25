class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        arr = []
        dict1 = {}

        # Count how many times each number appears
        for num in nums:
            dict1[num] = dict1.get(num, 0) + 1

        # Sort numbers by frequency, highest first
        sorted_dict1 = dict(
            sorted(dict1.items(), key=lambda item: item[1], reverse=True)
        )

        for i, key in enumerate(sorted_dict1):
            arr.append(key)
            if i == k - 1:
                return arr

        return arr
        
        

        

        