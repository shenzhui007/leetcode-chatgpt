from collections import Counter
from functools import lru_cache


class Solution:
    def findMinStep(self, board: str, hand: str) -> int:
        colors="RYBGW"
        impossible=len(hand)+1

        def clear(s):
            while True:
                i=0
                pieces=[]
                removed=False
                while i<len(s):
                    j=i+1
                    while j<len(s) and s[j]==s[i]:
                        j+=1
                    if j-i>=3:
                        removed=True
                    else:
                        pieces.append(s[i:j])
                    i=j
                if not removed:
                    return s
                s="".join(pieces)

        @lru_cache(None)
        def visit(s, counts):
            if not s:
                return 0
            if not any(counts):
                return impossible
            total=Counter(s)
            if any(number+counts[colors.index(ch)]<3 for ch,number in total.items()):
                return impossible
            best=impossible
            for c,ch in enumerate(colors):
                if not counts[c]:
                    continue
                nxt=counts[:c]+(counts[c]-1,)+counts[c+1:]
                for i in range(len(s)+1):
                    if i and s[i-1]==ch:
                        continue
                    useful=(i<len(s) and s[i]==ch) or (0<i<len(s) and s[i-1]==s[i] and s[i]!=ch)
                    if useful:
                        best=min(best,1+visit(clear(s[:i]+ch+s[i:]),nxt))
            return best

        answer=visit(board,tuple(hand.count(ch) for ch in colors))
        return answer if answer<=len(hand) else -1
