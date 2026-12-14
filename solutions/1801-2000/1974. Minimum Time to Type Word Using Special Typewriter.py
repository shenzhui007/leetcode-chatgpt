class Solution:
    def minTimeToType(self, word: str) -> int:
        total = len(word)
        previous = 'a'
        for c in word:
            distance = abs(ord(c)-ord(previous))
            total += min(distance,26-distance)
            previous = c
        return total
