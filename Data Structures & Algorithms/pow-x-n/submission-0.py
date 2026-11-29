"""
Edge cases: n == 0, x == 0
Solution 1.
x^n is effectively x*x*x*x.... So we can go in for loop
Time O(n) Space O(1)
Solution 2.
We can split e.g. x^8 into x^2 * x^2 * x^2 * x^2 and recursively return 
"""

class Solution:
    def myPow(self, x: float, n: int) -> float:
        def helper(x: float, n: int) -> float:
            if x == 0:
                return 0
            elif n == 0:
                return 1
            squared = helper(x, n // 2)
            result = squared * squared
            return x * result if n % 2 else result
        
        result = helper(x, abs(n))
        return result if n > 0 else 1/result
        
        