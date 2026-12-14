class Solution:
    def minEnd(self, n: int, x: int) -> int:
        # Encode n - 1 in the free positions of x, from low bits to high.
        index = n - 1
        result = x
        bit = 1
        while index:
            if not x & bit:
                if index & 1:
                    result |= bit
                index >>= 1
            bit <<= 1
        return result
