from array import array
from typing import List

class Solution:
    def maximizeXor(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        values = sorted(nums)
        nodes = array('i', [-1, -1])

        def insert(value):
            node = 0
            for shift in range(29, -1, -1):
                edge = 2 * node + ((value >> shift) & 1)
                if nodes[edge] == -1:
                    nodes[edge] = len(nodes) // 2
                    nodes.extend((-1, -1))
                node = nodes[edge]

        def largest(value):
            node = result = 0
            for shift in range(29, -1, -1):
                bit = (value >> shift) & 1
                other = nodes[2 * node + (bit ^ 1)]
                if other != -1:
                    result |= 1 << shift
                    node = other
                else:
                    node = nodes[2 * node + bit]
            return result

        results = [-1] * len(queries)
        added = 0
        for limit, value, index in sorted((m, x, i) for i, (x, m) in enumerate(queries)):
            while added < len(values) and values[added] <= limit:
                insert(values[added])
                added += 1
            if added:
                results[index] = largest(value)
        return results
