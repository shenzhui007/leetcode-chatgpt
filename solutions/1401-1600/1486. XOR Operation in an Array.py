class Solution:
    def xorOperation(self, n: int, start: int) -> int:
        def prefix_xor(end):
            return (end, 1, end + 1, 0)[end % 4]

        first = start // 2
        high_bits = prefix_xor(first + n - 1) ^ prefix_xor(first - 1)
        return (high_bits << 1) | (start & n & 1)
