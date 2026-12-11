class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        ending = total = 0
        for i, char in enumerate(s):
            ending += i - last.get(char, -1)
            total += ending
            last[char] = i
        return total
