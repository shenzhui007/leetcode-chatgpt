class Solution:
    def areSentencesSimilar(self, sentence1: str, sentence2: str) -> bool:
        first, second = sentence1.split(), sentence2.split()
        if len(first) > len(second):
            first, second = second, first
        left = 0
        while left < len(first) and first[left] == second[left]:
            left += 1
        right = 0
        while left + right < len(first) and first[-right - 1] == second[-right - 1]:
            right += 1
        return left + right == len(first)
