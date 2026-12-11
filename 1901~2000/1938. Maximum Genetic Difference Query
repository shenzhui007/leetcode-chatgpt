from typing import List

class Solution:
    def maxGeneticDifference(self, parents: List[int], queries: List[List[int]]) -> List[int]:
        n = len(parents)
        children = [[] for _ in parents]
        root = -1
        for node,parent in enumerate(parents):
            if parent == -1:
                root = node
            else:
                children[parent].append(node)
        grouped = [[] for _ in parents]
        for i,(node,value) in enumerate(queries):
            grouped[node].append((i,value))
        bits = max(n-1, max(value for _,value in queries)).bit_length()
        edges = [[-1,-1]]
        counts = [0]

        def update(value, delta):
            node = 0
            counts[node] += delta
            for shift in range(bits-1,-1,-1):
                bit = value >> shift & 1
                if edges[node][bit] == -1:
                    edges[node][bit] = len(edges)
                    edges.append([-1,-1])
                    counts.append(0)
                node = edges[node][bit]
                counts[node] += delta

        def best(value):
            node = result = 0
            for shift in range(bits-1,-1,-1):
                bit = value >> shift & 1
                opposite = edges[node][bit ^ 1]
                if opposite != -1 and counts[opposite]:
                    result |= 1 << shift
                    node = opposite
                else:
                    node = edges[node][bit]
            return result

        answer = [0] * len(queries)
        stack = [(root,False)]
        while stack:
            node,leaving = stack.pop()
            if leaving:
                update(node,-1)
                continue
            update(node,1)
            for i,value in grouped[node]:
                answer[i] = best(value)
            stack.append((node,True))
            stack.extend((child,False) for child in children[node])
        return answer
