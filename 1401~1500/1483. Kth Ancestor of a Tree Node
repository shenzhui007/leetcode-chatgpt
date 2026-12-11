from typing import List

class TreeAncestor:
    def __init__(self, n: int, parent: List[int]):
        self.ancestors = [parent[:]]
        for _ in range(1, n.bit_length()):
            previous = self.ancestors[-1]
            self.ancestors.append([previous[node] if node >= 0 else -1 for node in previous])

    def getKthAncestor(self, node: int, k: int) -> int:
        if k.bit_length() > len(self.ancestors):
            return -1
        bit = 0
        while k and node >= 0:
            if k & 1:
                node = self.ancestors[bit][node]
            bit += 1
            k >>= 1
        return node
