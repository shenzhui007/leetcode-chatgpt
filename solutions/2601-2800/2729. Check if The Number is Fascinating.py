class Solution:
    def isFascinating(self, n: int) -> bool:
        digits = f'{n}{2 * n}{3 * n}'
        return sorted(digits) == list('123456789')
