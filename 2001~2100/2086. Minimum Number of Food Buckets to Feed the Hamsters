class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        positions = list(hamsters)
        buckets = 0
        for i, char in enumerate(positions):
            if char != 'H':
                continue
            if i > 0 and positions[i - 1] == 'B':
                continue
            if i + 1 < len(positions) and positions[i + 1] == '.':
                positions[i + 1] = 'B'
            elif i > 0 and positions[i - 1] == '.':
                positions[i - 1] = 'B'
            else:
                return -1
            buckets += 1
        return buckets
