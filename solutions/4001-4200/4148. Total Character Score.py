class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        return sum(min(word.count(c), limit) for c, limit in zip(chars, limits))
