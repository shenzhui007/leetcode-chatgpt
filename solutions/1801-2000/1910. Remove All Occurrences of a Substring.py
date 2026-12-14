class Solution:
    def removeOccurrences(self, s: str, part: str) -> str:
        m = len(part)
        prefix = [0] * m
        matched = 0
        for i in range(1, m):
            while matched and part[i] != part[matched]:
                matched = prefix[matched - 1]
            if part[i] == part[matched]:
                matched += 1
            prefix[i] = matched

        stack = []
        states = []
        matched = 0
        for char in s:
            while matched and char != part[matched]:
                matched = prefix[matched - 1]
            if char == part[matched]:
                matched += 1
            stack.append(char)
            states.append(matched)
            if matched == m:
                del stack[-m:]
                del states[-m:]
                matched = states[-1] if states else 0
        return ''.join(stack)
