from typing import List

class Solution:
    def maxProduct(self, words: List[str]) -> int:
        n = len(words)
        bitmasks = [0] * n
        for i in range(n):
            for c in words[i]:
                bitmasks[i] |= 1 << (ord(c) - ord('a'))
        
        max_product = 0
        for i in range(n):
            for j in range(i+1, n):
                if not (bitmasks[i] & bitmasks[j]):
                    max_product = max(max_product, len(words[i]) * len(words[j]))
        
        return max_product
