class Solution:
    def countOperations(self, num1: int, num2: int) -> int:
        larger, smaller = max(num1, num2), min(num1, num2)
        operations = 0
        while smaller:
            quotient, remainder = divmod(larger, smaller)
            operations += quotient
            larger, smaller = smaller, remainder
        return operations
