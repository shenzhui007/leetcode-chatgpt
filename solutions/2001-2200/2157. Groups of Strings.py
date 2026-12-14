from collections import Counter
from typing import List

class Solution:
    def groupStrings(self, words: List[str]) -> List[int]:
        counts = Counter()
        for word in words:
            mask = 0
            for letter in word:
                mask |= 1 << (ord(letter) - ord('a'))
            counts[mask] += 1

        parent = {mask: mask for mask in counts}
        size = dict(counts)
        groups = len(counts)
        largest = max(size.values())

        def find(mask):
            while mask != parent[mask]:
                parent[mask] = parent[parent[mask]]
                mask = parent[mask]
            return mask

        def union(first, second):
            nonlocal groups, largest
            first, second = find(first), find(second)
            if first == second:
                return
            if size[first] < size[second]:
                first, second = second, first
            parent[second] = first
            size[first] += size[second]
            groups -= 1
            largest = max(largest, size[first])

        removed = {}
        for mask in counts:
            bits = mask
            while bits:
                bit = bits & -bits
                smaller = mask ^ bit
                if smaller in counts:
                    union(mask, smaller)
                previous = removed.setdefault(smaller, mask)
                if previous != mask:
                    union(mask, previous)
                bits ^= bit
        return [groups, largest]
