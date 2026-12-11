from collections import Counter

class Solution:
    def isItPossible(self, word1: str, word2: str) -> bool:
        first, second = Counter(word1), Counter(word2)
        for a, count_a in first.items():
            for b, count_b in second.items():
                if a == b:
                    if len(first) == len(second):
                        return True
                    continue
                size_a = len(first) - (count_a == 1) + (b not in first)
                size_b = len(second) - (count_b == 1) + (a not in second)
                if size_a == size_b:
                    return True
        return False
