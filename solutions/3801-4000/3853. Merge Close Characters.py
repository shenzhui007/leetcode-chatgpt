class Solution:
    def mergeCharacters(self, s: str, k: int) -> str:
        while True:
            for i, c in enumerate(s):
                j = s.find(c, i+1, i+k+1)
                if j >= 0:
                    s = s[:j]+s[j+1:]
                    break
            else:
                return s
