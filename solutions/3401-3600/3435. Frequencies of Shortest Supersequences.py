from typing import List


class Solution:
    def supersequences(self, words: List[str]) -> List[List[int]]:
        from itertools import combinations
        letters = sorted(set("".join(words)))
        pred = {x: 0 for x in letters}
        bit = {x: 1 << i for i, x in enumerate(letters)}
        for x, y in words:
            pred[y] |= bit[x]
        ans = []
        for size in range(len(letters), -1, -1):
            for once in combinations(letters, size):
                mask = sum(bit[x] for x in once)
                while mask:
                    for x in once:
                        if mask & bit[x] and not mask & pred[x]:
                            mask ^= bit[x]
                            break
                    else:
                        break
                if not mask:
                    row = [0]*26
                    for x in letters:
                        row[ord(x)-97] = 1 if x in once else 2
                    ans.append(row)
            if ans:
                return ans
