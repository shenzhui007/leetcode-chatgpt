from typing import List

class Solution:
    def maximumNumber(self, num: str, change: List[int]) -> str:
        digits = list(num)
        active = False
        for i,char in enumerate(digits):
            value = int(char)
            replacement = change[value]
            if replacement > value:
                active = True
            if active:
                if replacement < value:
                    break
                digits[i] = str(replacement)
        return ''.join(digits)
