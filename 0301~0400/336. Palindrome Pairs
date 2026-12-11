from typing import List


class Solution:
    def palindromePairs(self, words: List[str]) -> List[List[int]]:
        reversed_index = {word[::-1]: i for i, word in enumerate(words)}
        pairs = []
        for i, word in enumerate(words):
            for split in range(len(word) + 1):
                left, right = word[:split], word[split:]
                # A reversed prefix can follow a palindromic suffix.
                j = reversed_index.get(left)
                if j is not None and i != j and right == right[::-1]:
                    pairs.append([i, j])

                # Equal-length pairs are already covered by the first case.
                if split:
                    j = reversed_index.get(right)
                    if j is not None and i != j and left == left[::-1]:
                        pairs.append([j, i])
        return pairs
