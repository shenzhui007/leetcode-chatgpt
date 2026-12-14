class Solution:
    def removeSubstring(self, s: str, k: int) -> str:
        runs = []
        for c in s:
            if not runs or runs[-1][0] != c:
                runs.append([c, 0])
            runs[-1][1] += 1
            if c == ")" and runs[-1][1] == k and len(runs) > 1 and runs[-2][1] >= k:
                runs.pop()
                runs[-1][1] -= k
                if not runs[-1][1]:
                    runs.pop()
        return "".join(c*n for c, n in runs)
