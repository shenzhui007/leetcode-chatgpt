class Solution:
    def getSmallestString(self, s: str, k: int) -> str:
        result = list(s)
        for i, ch in enumerate(s):
            offset = ord(ch) - ord("a")
            cost = min(offset, 26 - offset)
            if cost > k:
                result[i] = chr(ord(ch) - k)
                break
            result[i] = "a"
            k -= cost
        return "".join(result)
