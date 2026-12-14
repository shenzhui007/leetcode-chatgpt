class Solution:
    def rearrangeString(self, s: str, x: str, y: str) -> str:
        return s.replace(x, "")+x*s.count(x)
