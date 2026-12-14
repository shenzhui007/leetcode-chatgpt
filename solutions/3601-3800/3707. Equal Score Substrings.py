class Solution:
    def scoreBalance(self, s: str) -> bool:
        total = sum(ord(c)-96 for c in s)
        for c in s:
            total -= 2*(ord(c)-96)
            if total == 0:
                return True
        return False
