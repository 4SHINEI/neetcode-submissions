class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency_map = {}
        for n in nums:
            if n in frequency_map:
                frequency_map[n] += 1
            else:
                frequency_map[n] = 1
        sorted_keys = sorted(frequency_map, key= frequency_map.get, reverse =True)
        return sorted_keys[:k]