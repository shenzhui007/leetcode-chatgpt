from math import isqrt


class Solution:
    def superpalindromesInRange(self, left: str, right: str) -> int:
        low, high = int(left), int(right)
        limit = isqrt(high)
        answer = 0
        for odd in (False, True):
            half = 1
            while True:
                s = str(half)
                root = int(s + (s[-2::-1] if odd else s[::-1]))
                if root > limit:
                    break
                square = root * root
                if square >= low:
                    text = str(square)
                    if text == text[::-1]:
                        answer += 1
                half += 1
        return answer
