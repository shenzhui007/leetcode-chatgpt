from typing import List


class Solution:
    def generateSchedule(self, n: int) -> List[List[int]]:
        if n < 5:
            return []
        ans = []
        for d in range(1, n):
            order = list(range(n))
            if d in (1, n-1):
                order = order[::2]+order[1::2]
            for start in range(n):
                if not ans or not set(ans[-1]).intersection((start, (start+d)%n)):
                    break
            for i in order:
                u = (i+start)%n
                ans.append([u, (u+d)%n])
        return ans
