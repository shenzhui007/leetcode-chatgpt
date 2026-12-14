class Solution:
    def sumOfMultiples(self, n: int) -> int:
        def multiples(d):
            count = n // d
            return d * count * (count + 1) // 2

        return (multiples(3) + multiples(5) + multiples(7)
                - multiples(15) - multiples(21) - multiples(35) + multiples(105))
