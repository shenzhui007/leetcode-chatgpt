class Solution:
    def lexicographicallySmallestString(self, s: str) -> str:
        n = len(s)
        empty = [set([i]) for i in range(n+1)]
        best = [""]*(n+1)
        for i in reversed(range(n)):
            for j in empty[i+1]:
                if j < n and abs(ord(s[i])-ord(s[j])) in (1, 25):
                    empty[i].update(empty[j+1])
            best[i] = min(s[j]+best[j+1] if j < n else "" for j in empty[i])
        return best[0]
