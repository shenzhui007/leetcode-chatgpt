class Solution:
    def queryString(self, s: str, n: int) -> bool:
        low = n // 2
        width = n.bit_length()
        seen = set()
        for i, ch in enumerate(s):
            if ch == "0":
                continue
            value = 0
            for j in range(i, min(i+width, len(s))):
                value = value * 2 + (s[j] == "1")
                if value > n:
                    break
                if value > low:
                    seen.add(value)
        return len(seen) == n - low
