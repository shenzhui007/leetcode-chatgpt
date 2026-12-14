from typing import List


class Solution:
    def canMakePalindromeQueries(self, s: str, queries: List[List[int]]) -> List[bool]:
        n = len(s)
        left = [[0] * 26]
        right = [[0] * 26]
        mismatch = [0]
        for i in range(n // 2):
            x, y = s[i], s[n - 1 - i]
            left.append(left[-1].copy())
            right.append(right[-1].copy())
            left[-1][ord(x) - 97] += 1
            right[-1][ord(y) - 97] += 1
            mismatch.append(mismatch[-1] + (x != y))

        if left[-1] != right[-1]:
            return [False] * len(queries)

        def possible(a, b, c, d):
            # Align the reversed second half and use half-open intervals.
            b += 1
            c, d = n - 1 - d, n - c
            lo = max(a, c)
            hi = max(lo, min(b, d))
            covered = (mismatch[b] - mismatch[a] + mismatch[d] - mismatch[c]
                       - (mismatch[hi] - mismatch[lo]))
            if covered != mismatch[-1]:
                return False

            # Match the fixed letters opposite the first interval. Equal overall
            # counts then force the same remaining multiset on both sides.
            for ch in range(26):
                needed = right[b][ch] - right[a][ch] - (right[hi][ch] - right[lo][ch])
                if left[b][ch] - left[a][ch] < needed:
                    return False
            return True

        return [possible(*query) for query in queries]
