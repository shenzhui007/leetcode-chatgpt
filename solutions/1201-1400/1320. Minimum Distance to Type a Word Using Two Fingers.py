class Solution:
    def minimumDistance(self, word: str) -> int:
        def dist(a,b):
            if a==26 or b==26:
                return 0
            x,y=divmod(a,6)
            u,v=divmod(b,6)
            return abs(x-u)+abs(y-v)

        previous=ord(word[0])-65
        dp=[float("inf")]*27
        dp[26]=0
        for ch in word[1:]:
            current=ord(ch)-65
            nxt=[cost+dist(previous,current) for cost in dp]
            nxt[previous]=min(nxt[previous],min(cost+dist(other,current) for other,cost in enumerate(dp)))
            dp=nxt
            previous=current
        return min(dp)
