class Solution:
    def longestBeautifulSubstring(self, word: str) -> int:
        start = best = 0
        distinct = 1
        for i in range(1, len(word)):
            if word[i] < word[i - 1]:
                start, distinct = i, 1
            elif word[i] > word[i - 1]:
                distinct += 1
            if distinct == 5:
                best = max(best, i - start + 1)
        return best
