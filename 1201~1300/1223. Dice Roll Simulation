from typing import List


class Solution:
    def dieSimulator(self, n: int, rollMax: List[int]) -> int:
        mod=10**9+7
        runs=[[1]+[0]*(limit-1) for limit in rollMax]
        for _ in range(n-1):
            totals=[sum(row)%mod for row in runs]
            total=sum(totals)%mod
            for i,row in enumerate(runs):
                runs[i]=[(total-totals[i])%mod]+row[:-1]
        return sum(map(sum,runs))%mod
