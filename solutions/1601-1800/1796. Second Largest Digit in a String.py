class Solution:
    def secondHighest(self, s: str) -> int:
        digits = sorted({int(char) for char in s if '0' <= char <= '9'})
        return digits[-2] if len(digits) >= 2 else -1
