class Solution:
    def maxRepeating(self, sequence: str, word: str) -> int:
        size, width = len(sequence), len(word)
        runs = [0] * (size + 1)
        for end in range(width, size + 1):
            if sequence.startswith(word, end - width):
                runs[end] = runs[end - width] + 1
        return max(runs)
