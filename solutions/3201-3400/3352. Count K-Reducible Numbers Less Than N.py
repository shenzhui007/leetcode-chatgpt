class Solution:
    def countKReducibleNumbers(self, s: str, k: int) -> int:
        mod = 1000000007
        n = len(s)
        steps = [0] * (n + 1)
        for i in range(2, n + 1):
            steps[i] = 1 + steps[i.bit_count()]
        less = [0] * (n + 1)
        ones = 0
        for i, bit in enumerate(s):
            for j in range(i+1, 0, -1):
                less[j] = (less[j] + less[j-1]) % mod
            if bit == "1":
                less[ones] += 1
                ones += 1
        return sum(less[i] for i in range(1, n+1) if steps[i] < k) % mod
