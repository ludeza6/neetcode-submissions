class Solution:
    def isValid(self, s: str) -> bool:
        
        if len(s) <= 1:
            return False

        stack = []

        pairs = {
            ")": "(",
            "}": "{",
            "]": "["
        }

        for c in s:
            if c == "(" or c == "{" or c == "[":
                stack.append(c)

            else:
                if not stack or pairs[c] != stack[-1]:
                    return False
            
                stack.pop()
        
        if not stack:
            return True
        return False