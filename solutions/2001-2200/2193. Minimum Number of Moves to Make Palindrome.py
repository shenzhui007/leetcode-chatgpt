class Solution:
    def minMovesToMakePalindrome(self, s: str) -> int:
        remaining = list(s)
        swaps = 0
        while remaining:
            last = remaining.pop()
            if last in remaining:
                partner = remaining.index(last)
                remaining.pop(partner)
                swaps += partner
            else:
                swaps += len(remaining) // 2
        return swaps
