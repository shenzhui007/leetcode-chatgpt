from collections import Counter

class Solution:
    def takeCharacters(self, s: str, k: int) -> int:
        outside = Counter(s)
        if any(outside[char] < k for char in 'abc'):
            return -1
        left = longest = 0
        for right, char in enumerate(s):
            outside[char] -= 1
            while outside[char] < k:
                outside[s[left]] += 1
                left += 1
            longest = max(longest, right - left + 1)
        return len(s) - longest
