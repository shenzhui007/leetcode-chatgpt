class Solution:
    def kthDigit(self, k: int) -> int:
        k -= 1
        width = first = 1
        while k >= 9 * first * width:
            k -= 9 * first * width
            width += 1
            first *= 10
        index, offset = divmod(k, width)
        x = first + index
        if x // 10 % 2:
            x += 9 - 2 * (x % 10)
        return int(str(x)[offset])
