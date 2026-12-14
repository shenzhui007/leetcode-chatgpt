class Solution:
    def beautifulSubstrings(self, s: str, k: int) -> int:
        total = 0
        for start in range(len(s)):
            vowels = 0
            for end in range(start, len(s)):
                vowels += s[end] in 'aeiou'
                if 2 * vowels == end - start + 1 and vowels * vowels % k == 0:
                    total += 1
        return total
