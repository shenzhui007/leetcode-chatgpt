from typing import List

class Solution:
    def minimumTimeRequired(self, jobs: List[int], k: int) -> int:
        jobs = sorted(jobs, reverse=True)
        loads = [0] * k

        def feasible(limit):
            def assign(index):
                if index == len(jobs):
                    return True
                job = jobs[index]
                seen = set()
                for worker, load in enumerate(loads):
                    if load in seen or load + job > limit:
                        continue
                    seen.add(load)
                    loads[worker] += job
                    valid = assign(index + 1)
                    loads[worker] -= job
                    if valid:
                        return True
                    if load == 0 or load + job == limit:
                        break
                return False
            return assign(0)

        low = max(jobs[0], (sum(jobs) + k - 1) // k)
        high = sum(jobs)
        while low < high:
            mid = (low + high) // 2
            if feasible(mid):
                high = mid
            else:
                low = mid + 1
        return low
