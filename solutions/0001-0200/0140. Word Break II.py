from typing import List

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        wordSet = set(wordDict)
        n = len(s)
        dp = [[] for _ in range(n+1)]
        dp[0] = ['']
        
        for i in range(1, n+1):
            for j in range(i):
                if s[j:i] in wordSet and dp[j]:
                    for sentence in dp[j]:
                        dp[i].append(sentence + ' ' + s[j:i] if sentence else s[j:i])
        return dp[n]
