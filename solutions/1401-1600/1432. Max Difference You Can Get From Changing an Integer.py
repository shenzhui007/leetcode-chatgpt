class Solution:
    def maxDiff(self, num: int) -> int:
        digits = str(num)
        largest = digits
        for digit in digits:
            if digit != '9':
                largest = digits.replace(digit, '9')
                break

        smallest = digits
        if digits[0] != '1':
            smallest = digits.replace(digits[0], '1')
        else:
            for digit in digits[1:]:
                if digit not in '01':
                    smallest = digits.replace(digit, '0')
                    break
        return int(largest) - int(smallest)
