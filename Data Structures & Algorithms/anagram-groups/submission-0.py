class Solution:
    from collections import defaultdict
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map = defaultdict(list)

        for s in strs:

            letter_keys = sorted(s)
            sorted_key = "".join(letter_keys)
            anagram_map[sorted_key].append(s)
            
        return list(anagram_map.values())

