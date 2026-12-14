from collections import Counter
from itertools import groupby


class Solution:
    def maxRepOpt1(self, text: str) -> int:
        total=Counter(text)
        runs=[(ch,sum(1 for _ in group)) for ch,group in groupby(text)]
        best=0
        for i,(ch,length) in enumerate(runs):
            best=max(best,min(total[ch],length+1))
            if i+2<len(runs) and runs[i+1][1]==1 and runs[i+2][0]==ch:
                best=max(best,min(total[ch],length+runs[i+2][1]+1))
        return best
