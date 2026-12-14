class Solution:
    def minStartingIndex(self, s: str, pattern: str) -> int:
        def z(t):
            a = [0] * len(t)
            left = right = 0
            for i in range(1, len(t)):
                if i < right:
                    a[i] = min(right - i, a[i - left])
                while i + a[i] < len(t) and t[a[i]] == t[i + a[i]]:
                    a[i] += 1
                if i + a[i] > right:
                    left, right = i, i + a[i]
            return a

        n, m = len(s), len(pattern)
        front = z(pattern + "#" + s)
        back = z(pattern[::-1] + "#" + s[::-1])
        for i in range(n - m + 1):
            if front[m + 1 + i] + back[n + 1 - i] >= m - 1:
                return i
        return -1
