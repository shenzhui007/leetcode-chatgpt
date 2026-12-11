class Solution:
    def deleteString(self, s: str) -> int:
        length = len(s)
        common = [0] * (length + 1)
        deletions = [1] * length
        for i in range(length - 1, -1, -1):
            best = 1
            char = s[i]
            for j in range(i + 1, length):
                if char == s[j]:
                    common[j] = common[j + 1] + 1
                    if common[j] >= j - i:
                        best = max(best, 1 + deletions[j])
                else:
                    common[j] = 0
            deletions[i] = best
        return deletions[0]
