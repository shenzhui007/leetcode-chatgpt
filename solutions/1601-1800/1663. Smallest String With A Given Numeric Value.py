class Solution:
    def getSmallestString(self, n: int, k: int) -> str:
        full, remainder = divmod(k - n, 25)
        middle = chr(ord('a') + remainder) if remainder else ''
        return 'a' * (n - full - len(middle)) + middle + 'z' * full
