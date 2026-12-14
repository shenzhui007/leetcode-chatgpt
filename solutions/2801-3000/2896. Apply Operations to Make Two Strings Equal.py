class Solution:
    def minOperations(self, s1: str, s2: str, x: int) -> int:
        positions = [i for i, (a, b) in enumerate(zip(s1, s2)) if a != b]
        if len(positions) % 2:
            return -1
        if not positions:
            return 0

        # Double costs so each endpoint of an arbitrary flip pair costs x.
        previous, current = 0, x
        for i in range(1, len(positions)):
            gap = positions[i] - positions[i - 1]
            previous, current = current, min(current + x, previous + 2 * gap)
        return current // 2
