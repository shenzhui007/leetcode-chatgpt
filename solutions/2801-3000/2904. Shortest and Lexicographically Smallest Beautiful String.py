class Solution:
    def shortestBeautifulSubstring(self, s: str, k: int) -> str:
        ones = [i for i, ch in enumerate(s) if ch == '1']
        candidates = (s[ones[i]:ones[i + k - 1] + 1] for i in range(len(ones) - k + 1))
        return min(candidates, key=lambda sub: (len(sub), sub), default='')
