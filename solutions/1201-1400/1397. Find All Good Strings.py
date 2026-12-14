from collections import defaultdict

class Solution:
    def findGoodStrings(self, n: int, s1: str, s2: str, evil: str) -> int:
        mod=10**9+7
        m=len(evil)
        lps=[0]*m
        j=0
        for i in range(1,m):
            while j and evil[i]!=evil[j]:
                j=lps[j-1]
            if evil[i]==evil[j]:
                j+=1
            lps[i]=j

        nxt=[[0]*26 for _ in range(m)]
        for j in range(m):
            for c in range(26):
                if c==ord(evil[j])-97:
                    nxt[j][c]=j+1
                elif j:
                    nxt[j][c]=nxt[lps[j-1]][c]

        dp={(0,True,True):1}
        for a,b in zip(s1,s2):
            lower,upper=ord(a)-97,ord(b)-97
            new=defaultdict(int)
            for (j,lo,hi),ways in dp.items():
                start,end=lower if lo else 0,upper if hi else 25
                for c in range(start,end+1):
                    k=nxt[j][c]
                    if k<m:
                        key=(k,lo and c==lower,hi and c==upper)
                        new[key]=(new[key]+ways)%mod
            dp=new
        return sum(dp.values())%mod
