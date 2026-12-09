class Solution:
    def myPow(self, x: float, n: int) -> float:
        # each value can be devided and calculated as x^2 * x^2 ...
        # odd numbers: x**2 * x**2 * x, even numbers: x**2 * x**2
        # Time: O(logn)
        def power_of_two(x: float, n: int) -> float:
            if x == 0:
                return 0
            if n == 0:
                return 1

            result = power_of_two(x, n // 2)
            squared = result * result

            return x*squared if n % 2 else squared
        
        result = power_of_two(x, abs(n))
        return result if n >= 0 else 1/ result