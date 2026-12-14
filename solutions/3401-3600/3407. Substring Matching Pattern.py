class Solution:
    def hasMatch(self, s: str, p: str) -> bool:
        a, b = p.split("*")
        i = s.find(a)
        return i >= 0 and s.find(b, i+len(a)) >= 0
