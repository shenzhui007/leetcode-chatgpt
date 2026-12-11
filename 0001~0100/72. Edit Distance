class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # Keep the shorter word on the columns to store only O(min(m, n)) distances.
        if len(word1) < len(word2):
            word1, word2 = word2, word1

        previous = list(range(len(word2) + 1))
        for i, a in enumerate(word1, 1):
            current = [i]
            for j, b in enumerate(word2, 1):
                if a == b:
                    current.append(previous[j - 1])
                else:
                    current.append(1 + min(previous[j], current[-1], previous[j - 1]))
            previous = current
        return previous[-1]
