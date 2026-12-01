"""
strs = ["act","pots","tops","cat","stop","hat"]
output = [["act", "cat"], ["hat"] etc]

Solutions:
1. Create copy list containing elements [item, idx], sort this list, return output based on ids from original list. Time O(n^2log(n)) Memory: O(n)
2. Lowercase english has 26 chars, so we can create [0]*26, for each letter in word += 1. Next: dictionary freq : list of words
Memory: O(n)
Time: O(n^2)

Edge cases:
1. lowercase English
"""
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq_to_group = {}

        for s in strs:
            freq = [0] * 26
            for char in s:
                freq[ord(char) - ord('a')] += 1
            if tuple(freq) in freq_to_group:
                freq_to_group[tuple(freq)].append(s)
            else:
                freq_to_group[tuple(freq)] = [s]
        
        return list(freq_to_group.values())

        