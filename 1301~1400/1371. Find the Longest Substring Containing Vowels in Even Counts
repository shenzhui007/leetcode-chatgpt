class Solution:
    def findTheLongestSubstring(self, s: str) -> int:
        bit={c:1<<i for i,c in enumerate('aeiou')}
        first={0:-1}
        mask=ans=0
        for i,c in enumerate(s):
            mask^=bit.get(c,0)
            first.setdefault(mask,i)
            ans=max(ans,i-first[mask])
        return ans
