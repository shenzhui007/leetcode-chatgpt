class Solution:
    def lengthAfterTransformations(self, s: str, t: int) -> int:
        counts = [0] * 26
        for ch in s:
            counts[ord(ch) - 97] += 1
        for _ in range(t):
            counts = counts[-1:] + counts[:-1]
            counts[1] = (counts[0] + counts[1]) % 1000000007
        return sum(counts) % 1000000007
