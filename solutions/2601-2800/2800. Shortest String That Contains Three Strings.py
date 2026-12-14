from itertools import permutations


class Solution:
    def minimumString(self, a: str, b: str, c: str) -> str:
        def merge(left, right):
            if right in left:
                return left
            if left in right:
                return right
            for overlap in range(min(len(left), len(right)), 0, -1):
                if left.endswith(right[:overlap]):
                    return left + right[overlap:]
            return left + right

        candidates = (merge(merge(x, y), z) for x, y, z in permutations((a, b, c)))
        return min(candidates, key=lambda s: (len(s), s))
