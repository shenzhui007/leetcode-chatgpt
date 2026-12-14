from collections import Counter

class Solution:
    def equalFrequency(self, word: str) -> bool:
        counts = Counter(word)
        for char in counts:
            counts[char] -= 1
            remaining = {count for count in counts.values() if count}
            counts[char] += 1
            if len(remaining) == 1:
                return True
        return False
