class Solution:
    def reverseByType(self, s: str) -> str:
        groups = [[], []]
        for c in s:
            groups[c.isalpha()].append(c)
        return "".join(groups[c.isalpha()].pop() for c in s)
