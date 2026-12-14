from typing import List

class Solution:
    def distributeCookies(self, cookies: List[int], k: int) -> int:
        bags = sorted(cookies, reverse=True)
        loads = [0] * k
        best = sum(bags)

        def assign(index, current_max):
            nonlocal best
            if index == len(bags):
                best = min(best, current_max)
                return

            seen = set()
            for child, load in enumerate(loads):
                if load in seen:
                    continue
                seen.add(load)
                updated = load + bags[index]
                if updated >= best:
                    continue
                loads[child] = updated
                assign(index + 1, max(current_max, updated))
                loads[child] = load
                if load == 0:
                    break

        assign(0, 0)
        return best
