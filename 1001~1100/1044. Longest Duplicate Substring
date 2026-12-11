class Solution:
    def longestDupSubstring(self, s: str) -> str:
        n = len(s)
        suffixes = list(range(n))
        ranks = [ord(ch) for ch in s]
        width = 1
        while width < n:
            keys = [(ranks[i], ranks[i+width] if i+width < n else -1)
                    for i in range(n)]
            suffixes.sort(key=keys.__getitem__)
            nxt = [0]*n
            for j in range(1,n):
                a, b = suffixes[j-1], suffixes[j]
                nxt[b] = nxt[a] + (keys[a] != keys[b])
            ranks = nxt
            if ranks[suffixes[-1]] == n-1:
                break
            width *= 2

        longest = start = common = 0
        for i in range(n):
            r = ranks[i]
            if r == 0:
                common = 0
                continue
            j = suffixes[r-1]
            while i+common < n and j+common < n and s[i+common] == s[j+common]:
                common += 1
            if common > longest:
                longest, start = common, i
            if common:
                common -= 1
        return s[start:start+longest]
