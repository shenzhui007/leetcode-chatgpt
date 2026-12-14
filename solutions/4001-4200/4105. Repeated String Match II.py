class Solution:
    def repeatedStringMatch(self, a: str, b: str, x: int, y: int) -> bool:
        from math import lcm
        room = len(a) * x - len(b) * y
        if room < 0:
            return False
        length = min(len(b) * y, lcm(len(a), len(b)))
        pattern = b * (length // len(b))
        offset = (a * (length // len(a) + 2)).find(pattern)
        return 0 <= offset <= room
