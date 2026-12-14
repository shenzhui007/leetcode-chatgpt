class Solution:
    def numberOfWays(self, corridor: str) -> int:
        mod = 10**9 + 7
        seats = 0
        previous = 0
        ways = 1
        for i, char in enumerate(corridor):
            if char != 'S':
                continue
            if seats and seats % 2 == 0:
                ways = ways * (i - previous) % mod
            seats += 1
            previous = i
        return ways if seats > 0 and seats % 2 == 0 else 0
