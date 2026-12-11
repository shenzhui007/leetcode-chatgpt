from collections import Counter

class Solution:
    def numSplits(self, s: str) -> int:
        suffix = Counter(s)
        prefix = set()
        splits = 0
        for index in range(len(s) - 1):
            char = s[index]
            prefix.add(char)
            suffix[char] -= 1
            if suffix[char] == 0:
                del suffix[char]
            splits += len(prefix) == len(suffix)
        return splits
