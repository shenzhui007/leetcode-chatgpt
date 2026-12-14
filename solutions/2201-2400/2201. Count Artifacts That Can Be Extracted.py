from typing import List

class Solution:
    def digArtifacts(self, n: int, artifacts: List[List[int]], dig: List[List[int]]) -> int:
        excavated = set(map(tuple, dig))
        return sum(all((row, col) in excavated
                       for row in range(top, bottom + 1)
                       for col in range(left, right + 1))
                   for top, left, bottom, right in artifacts)
