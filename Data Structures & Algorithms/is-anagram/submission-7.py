"""
Easiest: sort two strings and compare them O(nlogn + mlogm)
Use dictionary in Python O(n+m) to count elements
Lowercase english letters - there are only 26 of those
"""
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        # count_s = {}
        # count_t = {}

        # for i in range(len(s)):
        #     count_s[s[i]] = count_s.get(s[i], 0) + 1
        #     count_t[t[i]] = count_t.get(t[i], 0) + 1

        # return count_s == count_t
        frequency = [0] * 26
        for i in range(len(s)):
            frequency[ord(s[i]) - ord('a')] += 1
            frequency[ord(t[i]) - ord('a')] -= 1

        for i in frequency:
            if i:
                return False
        return True
        

        
        