class Solution:
    def lexSmallestAfterDeletion(self, s: str) -> str:
        from collections import Counter
        count = Counter(s)
        stack = []
        for c in s:
            while stack and stack[-1] > c and count[stack[-1]] > 1:
                count[stack.pop()] -= 1
            stack.append(c)
        while count[stack[-1]] > 1:
            count[stack.pop()] -= 1
        return "".join(stack)
