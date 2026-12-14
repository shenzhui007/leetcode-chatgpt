class Solution:
    def countKConstraintSubstrings(self, s: str, k: int) -> int:
        left = total = 0
        counts = [0, 0]
        for right, ch in enumerate(s):
            counts[int(ch)] += 1
            while min(counts) > k:
                counts[int(s[left])] -= 1
                left += 1
            total += right - left + 1
        return total
