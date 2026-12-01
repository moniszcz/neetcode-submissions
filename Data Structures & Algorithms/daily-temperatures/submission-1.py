"""
temperatures = [30,38,30,36,35,40,28]
                 1, 4, 1, 2, 1, 0, 0

Solutions:
1. Two for loops - for each temperature search for the nearest higher temp, T: O(n^2), M: O(1)
2. Stack - push day on stack if temperature is lower, pop when higher is found            
"""
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = [] # (temp, idx)

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                _, last_idx = stack.pop()
                result[last_idx] = i - last_idx
            stack.append((t, i))
        
        return result



        