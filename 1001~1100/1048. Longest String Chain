from typing import List


class Solution:
    def longestStrChain(self, words: List[str]) -> int:
        dp = {}
        for word in sorted(words, key=len):
            dp[word] = 1 + max((dp.get(word[:i]+word[i+1:],0)
                                for i in range(len(word))), default=0)
        return max(dp.values())
