class Solution:
    def maximumSubsequenceCount(self, text: str, pattern: str) -> int:
        first, second = pattern
        first_count = second_count = existing = 0
        for char in text:
            if char == second:
                existing += first_count
                second_count += 1
            if char == first:
                first_count += 1
        return existing + max(first_count, second_count)
