class Solution:
    def minOperations(self, word1: str, word2: str) -> int:
        from collections import Counter

        def cost(a, b):
            unpaired = Counter()
            ans = 0
            for x, y in zip(a, b):
                if x != y:
                    if unpaired[y, x]:
                        unpaired[y, x] -= 1
                    else:
                        unpaired[x, y] += 1
                        ans += 1
            return ans

        dp = [0]
        for i in range(1, len(word1)+1):
            best = i
            for j in range(i):
                a, b = word1[j:i], word2[j:i]
                best = min(best, dp[j]+min(cost(a, b), 1+cost(a[::-1], b)))
            dp.append(best)
        return dp[-1]
