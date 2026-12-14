class Solution:
    def countSubstrings(self, s: str, t: str) -> int:
        matches = [0] * (len(t) + 1)
        differs = [0] * (len(t) + 1)
        total = 0
        for a in s:
            for j in range(len(t), 0, -1):
                if a == t[j - 1]:
                    matches[j] = matches[j - 1] + 1
                    differs[j] = differs[j - 1]
                else:
                    differs[j] = matches[j - 1] + 1
                    matches[j] = 0
                total += differs[j]
        return total
