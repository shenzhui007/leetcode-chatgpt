class Solution:
    def findMinFibonacciNumbers(self, k: int) -> int:
        fib = [1, 2]
        while fib[-1] + fib[-2] <= k:
            fib.append(fib[-1] + fib[-2])
        count = 0
        for value in reversed(fib):
            if value <= k:
                k -= value
                count += 1
        return count
