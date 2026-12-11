from typing import List

class Solution:
    def maximumSegmentSum(self, nums: List[int], removeQueries: List[int]) -> List[int]:
        length = len(nums)
        parent = [-1] * length
        size = [1] * length
        total = nums[:]

        def find(i):
            while i != parent[i]:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        def union(a, b):
            a, b = find(a), find(b)
            if a != b:
                if size[a] < size[b]:
                    a, b = b, a
                parent[b] = a
                size[a] += size[b]
                total[a] += total[b]

        answer = [0] * length
        largest = 0
        for step in range(length - 1, -1, -1):
            answer[step] = largest
            position = removeQueries[step]
            parent[position] = position
            for neighbor in (position - 1, position + 1):
                if 0 <= neighbor < length and parent[neighbor] != -1:
                    union(position, neighbor)
            largest = max(largest, total[find(position)])
        return answer
