class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        first = {}
        longest = -1
        for i, letter in enumerate(s):
            if letter in first:
                longest = max(longest, i - first[letter] - 1)
            else:
                first[letter] = i
        return longest
