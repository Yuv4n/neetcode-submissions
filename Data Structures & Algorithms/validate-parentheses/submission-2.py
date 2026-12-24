class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        items = {'(':')', '{':'}', '[':']'}
        for char in s:
            if char in items:
                stack.append(char)
            else:
                if stack:
                    if char == items[stack.pop()]:
                        pass
                    else:
                        return False
                else:
                    return False
        if stack:
            return False
        else:
            return True
            
