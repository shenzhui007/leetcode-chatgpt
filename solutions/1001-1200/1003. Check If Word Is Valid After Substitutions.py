class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for ch in s:
            if ch == "c":
                if len(stack) < 2 or stack[-2:] != ["a", "b"]:
                    return False
                stack.pop()
                stack.pop()
            else:
                stack.append(ch)
        return not stack
