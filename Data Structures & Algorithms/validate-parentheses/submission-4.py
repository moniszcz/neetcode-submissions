class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        correct_brackets = {"(": ")", "{": "}", "[": "]"}

        for char in s:
            if char in correct_brackets:
                stack.append(char)
            else:
                if stack:
                    last_bracket = stack.pop()
                    if correct_brackets[last_bracket] != char:
                        return False
                else:
                    return False
        
        return len(stack) == 0
        