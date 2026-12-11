from typing import List

class Solution:
    def minimizeTheDifference(self, mat: List[List[int]], target: int) -> int:
        sums = 1
        for row in mat:
            reachable = 0
            for value in set(row):
                reachable |= sums << value
            sums = reachable
        below = sums & ((1 << (target+1))-1)
        answer = target-below.bit_length()+1 if below else float('inf')
        above = sums >> target
        if above:
            answer = min(answer,(above & -above).bit_length()-1)
        return answer
