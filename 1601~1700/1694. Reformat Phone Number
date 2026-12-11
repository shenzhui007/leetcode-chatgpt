class Solution:
    def reformatNumber(self, number: str) -> str:
        digits = ''.join(char for char in number if char.isdigit())
        groups = []
        start = 0
        while len(digits) - start > 4:
            groups.append(digits[start:start + 3])
            start += 3
        if len(digits) - start == 4:
            groups.extend((digits[start:start + 2], digits[start + 2:]))
        else:
            groups.append(digits[start:])
        return '-'.join(groups)
