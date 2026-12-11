class Solution:
    def countHomogenous(self, s: str) -> int:
        total = length = 0
        previous = ''
        for char in s:
            length = length + 1 if char == previous else 1
            total += length
            previous = char
        return total % (10**9 + 7)
