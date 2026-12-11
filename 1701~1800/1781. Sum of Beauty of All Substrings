class Solution:
    def beautySum(self, s: str) -> int:
        total = 0
        for i in range(len(s)):
            frequencies = [0] * 26
            for j in range(i, len(s)):
                frequencies[ord(s[j]) - 97] += 1
                total += max(frequencies) - min(x for x in frequencies if x)
        return total
