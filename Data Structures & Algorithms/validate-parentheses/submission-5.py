class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        correct_brackets = {"(": ")", "{": "}", "[": "]"}

        for char in s:
            if char in correct_brackets:
                stack.append(char)
            else:
                if stack and correct_brackets[stack[-1]] == char:
                    stack.pop()
                else:
                    return False
        
        return len(stack) == 0
        