from typing import List

class Solution:
    def rankTeams(self, votes: List[str]) -> str:
        n=len(votes[0])
        counts={c:[0]*n for c in votes[0]}
        for s in votes:
            for i,c in enumerate(s):
                counts[c][i]-=1
        return ''.join(sorted(counts,key=lambda c:(counts[c],c)))
