class Solution:
    def isHappy(self, n: int) -> bool:

        def sum_of_digits(n: int) -> int:
            output = 0 

            while n:
                digit = n % 10
                output += digit * digit
                n = n // 10

            return output

        seen = set()
        while n not in seen and n != 1:
            seen.add(n)
            n = sum_of_digits(n)
        
        return n == 1
