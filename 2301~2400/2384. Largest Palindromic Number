from collections import Counter
from string import digits

class Solution:
    def largestPalindromic(self, num: str) -> str:
        counts = Counter(num)
        left = []
        middle = ''
        for digit in reversed(digits):
            pairs, extra = divmod(counts[digit], 2)
            if extra and not middle:
                middle = digit
            if pairs and (digit != '0' or left):
                left.append(digit * pairs)
        prefix = ''.join(left)
        return prefix + middle + prefix[::-1] or '0'
