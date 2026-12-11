from typing import List

class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: List[List[int]]) -> List[int]:
        incoming = {end for _, end in edges}
        return [vertex for vertex in range(n) if vertex not in incoming]
