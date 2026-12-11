from typing import List

class Solution:
    def longestRepeating(self, s: str, queryCharacters: str, queryIndices: List[int]) -> List[int]:
        def merge(left, right):
            llen, first, left_last, prefix, left_suffix, left_best = left
            rlen, right_first, last, right_prefix, suffix, right_best = right
            if not llen:
                return right
            if not rlen:
                return left

            best = max(left_best, right_best)
            if left_last == right_first:
                best = max(best, left_suffix + right_prefix)
                if prefix == llen:
                    prefix += right_prefix
                if suffix == rlen:
                    suffix += left_suffix
            return (llen + rlen, first, last, prefix, suffix, best)

        base = 1 << (len(s) - 1).bit_length()
        tree = [(0, '', '', 0, 0, 0)] * (2 * base)
        for i, char in enumerate(s):
            tree[base + i] = (1, char, char, 1, 1, 1)
        for i in range(base - 1, 0, -1):
            tree[i] = merge(tree[2 * i], tree[2 * i + 1])

        answer = []
        for char, index in zip(queryCharacters, queryIndices):
            i = base + index
            if tree[i][1] != char:
                tree[i] = (1, char, char, 1, 1, 1)
                while i > 1:
                    i //= 2
                    tree[i] = merge(tree[2 * i], tree[2 * i + 1])
            answer.append(tree[1][-1])
        return answer
