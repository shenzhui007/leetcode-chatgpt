class Solution:
    def minimumDeletions(self, s: str) -> int:
        seen_b = deletions = 0
        for char in s:
            if char == 'b':
                seen_b += 1
            else:
                deletions = min(deletions + 1, seen_b)
        return deletions
