class Solution:
    def minCharacters(self, a: str, b: str) -> int:
        counts_a = [0] * 26
        counts_b = [0] * 26
        for char in a:
            counts_a[ord(char) - 97] += 1
        for char in b:
            counts_b[ord(char) - 97] += 1
        best = len(a) + len(b) - max(x + y for x, y in zip(counts_a, counts_b))
        prefix_a = prefix_b = 0
        for i in range(25):
            prefix_a += counts_a[i]
            prefix_b += counts_b[i]
            best = min(best, len(a) - prefix_a + prefix_b,
                       len(b) - prefix_b + prefix_a)
        return best
