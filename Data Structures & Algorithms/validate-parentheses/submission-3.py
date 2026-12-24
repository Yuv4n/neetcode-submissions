class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        items = {'(':')', '{':'}', '[':']'}
        for char in s:
            if char in items:
                stack.append(char)
            else:
                if not stack or char != items[stack.pop()]:
                    return False
        return not stack
            
