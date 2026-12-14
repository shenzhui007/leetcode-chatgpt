from typing import List

class Solution:
    def removeInvalidParentheses(self, s: str) -> List[str]:
        def is_valid(s):
            count = 0
            for char in s:
                if char == "(":
                    count += 1
                elif char == ")":
                    count -= 1
                    if count < 0:
                        return False
            return count == 0
        
        level = {s}
        while True:
            valid = []
            for s in level:
                if is_valid(s):
                    valid.append(s)
            if valid:
                return valid
            next_level = set()
            for s in level:
                for i in range(len(s)):
                    if s[i] in ("(", ")"):
                        next_level.add(s[:i] + s[i+1:])
            level = next_level
