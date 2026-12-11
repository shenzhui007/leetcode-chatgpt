from typing import List

class Solution:
    def countHighestScoreNodes(self, parents: List[int]) -> int:
        n = len(parents)
        children = [[] for _ in parents]
        for child in range(1,n):
            children[parents[child]].append(child)
        order = [0]
        for u in order:
            order.extend(children[u])
        size = [1]*n
        best = count = 0
        for u in reversed(order):
            score = 1
            for v in children[u]:
                size[u] += size[v]
                score *= size[v]
            score *= max(1,n-size[u])
            if score > best:
                best,count = score,1
            elif score == best:
                count += 1
        return count
