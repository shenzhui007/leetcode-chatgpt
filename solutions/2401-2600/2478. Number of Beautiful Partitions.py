class Solution:
    def beautifulPartitions(self, s: str, k: int, minLength: int) -> int:
        primes = '2357'
        if s[0] not in primes or s[-1] in primes or k * minLength > len(s):
            return 0
        cuts = [0]
        cuts.extend(i for i in range(1, len(s)) if s[i - 1] not in primes and s[i] in primes)
        cuts.append(len(s))

        mod = 10**9 + 7
        ways = [1] + [0] * (len(cuts) - 1)
        for _ in range(k):
            previous = ways
            ways = [0] * len(cuts)
            start = total = 0
            for end, cut in enumerate(cuts):
                while cuts[start] <= cut - minLength:
                    total = (total + previous[start]) % mod
                    start += 1
                ways[end] = total
        return ways[-1]
