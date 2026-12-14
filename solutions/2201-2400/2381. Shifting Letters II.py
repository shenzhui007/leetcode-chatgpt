from typing import List

class Solution:
    def shiftingLetters(self, s: str, shifts: List[List[int]]) -> str:
        delta = [0] * (len(s) + 1)
        for start, end, direction in shifts:
            change = 1 if direction else -1
            delta[start] += change
            delta[end + 1] -= change

        current = 0
        result = []
        for i, char in enumerate(s):
            current += delta[i]
            index = (ord(char) - ord('a') + current) % 26
            result.append(chr(ord('a') + index))
        return ''.join(result)
