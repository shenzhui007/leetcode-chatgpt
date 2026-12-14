class Solution:
    def maxPartitionsAfterOperations(self, s: str, k: int) -> int:
        if k == 26:
            return 1

        def scan(chars):
            # Before each character, report closed groups and the open group.
            closed = mask = 0
            for ch in chars:
                yield closed, mask
                bit = 1 << (ord(ch) - 97)
                if (mask | bit).bit_count() > k:
                    closed += 1
                    mask = bit
                else:
                    mask |= bit

        suffix = list(scan(reversed(s)))
        best = 1
        for (left, a), (right, b) in zip(scan(s), reversed(suffix)):
            distinct = (a | b).bit_count()
            if distinct < k:
                middle = 1
            elif a.bit_count() == b.bit_count() == k and distinct < 26:
                # A letter absent from both full groups must stand alone.
                middle = 3
            else:
                middle = 2
            best = max(best, left + middle + right)
        return best
