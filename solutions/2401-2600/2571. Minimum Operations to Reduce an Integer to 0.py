class Solution:
    def minOperations(self, n: int) -> int:
        moves = 0
        while n:
            if n & 1:
                # Choose the signed low bit that clears the next bit too.
                n = n + 1 if n % 4 == 3 else n - 1
                moves += 1
            n >>= 1
        return moves
