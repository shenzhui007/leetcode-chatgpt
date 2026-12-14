class Solution:
    def longestSubsequence(self, s: str, k: int) -> int:
        length = value = 0
        max_bits = k.bit_length()
        for char in reversed(s):
            if char == '0':
                length += 1
            elif length < max_bits and value + (1 << length) <= k:
                value += 1 << length
                length += 1
        return length
