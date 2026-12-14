from typing import List


class Solution:
    def numSimilarGroups(self, strs: List[str]) -> int:
        words = list(set(strs))
        parent = list(range(len(words)))
        size = [1] * len(words)

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def similar(a, b):
            mismatches = 0
            for x, y in zip(a, b):
                if x != y:
                    mismatches += 1
                    if mismatches > 2:
                        return False
            # All words are anagrams, so two mismatches can be swapped.
            return mismatches in (0, 2)

        groups = len(words)
        for i in range(len(words)):
            for j in range(i):
                a, b = find(i), find(j)
                if a == b or not similar(words[i], words[j]):
                    continue
                if size[a] < size[b]:
                    a, b = b, a
                parent[b] = a
                size[a] += size[b]
                groups -= 1
        return groups
