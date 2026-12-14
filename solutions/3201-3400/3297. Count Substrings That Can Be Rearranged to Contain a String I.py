class Solution:
    def validSubstringCount(self, word1: str, word2: str) -> int:
        from collections import Counter
        need = Counter(word2)
        missing = len(word2)
        left = total = 0
        for c in word1:
            missing -= need[c] > 0
            need[c] -= 1
            while not missing:
                x = word1[left]
                left += 1
                need[x] += 1
                missing += need[x] > 0
            total += left
        return total
