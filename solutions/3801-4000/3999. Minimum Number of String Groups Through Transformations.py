from typing import List


class Solution:
    def minimumGroups(self, words: List[str]) -> int:
        def canon(s):
            n = len(s)
            t = s+s
            i, j, k = 0, 1, 0
            while max(i, j, k) < n:
                if t[i+k] == t[j+k]:
                    k += 1
                    continue
                if t[i+k] > t[j+k]:
                    i += k+1
                    i += i == j
                else:
                    j += k+1
                    j += i == j
                k = 0
            a = min(i, j)
            return t[a:a+n]

        return len({(canon(s[::2]), canon(s[1::2])) for s in words})
