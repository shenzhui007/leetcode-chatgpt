class Solution:
    def secondsToRemoveOccurrences(self, s: str) -> int:
        zeros = time = 0
        for char in s:
            if char == '0':
                zeros += 1
            elif zeros:
                time = max(time + 1, zeros)
        return time
