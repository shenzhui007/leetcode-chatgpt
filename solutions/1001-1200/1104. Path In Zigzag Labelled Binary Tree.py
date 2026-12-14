from typing import List


class Solution:
    def pathInZigZagTree(self, label: int) -> List[int]:
        path = []
        while label:
            path.append(label)
            lo = 1 << (label.bit_length()-1)
            hi = 2*lo-1
            label = (lo+hi-label)//2
        return path[::-1]
