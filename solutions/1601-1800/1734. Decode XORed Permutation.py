from typing import List

class Solution:
    def decode(self, encoded: List[int]) -> List[int]:
        first = 0
        for value in range(1, len(encoded) + 2):
            first ^= value
        for i in range(1, len(encoded), 2):
            first ^= encoded[i]
        perm = [first]
        for value in encoded:
            perm.append(perm[-1] ^ value)
        return perm
