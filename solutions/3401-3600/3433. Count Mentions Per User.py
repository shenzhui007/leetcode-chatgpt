from typing import List


class Solution:
    def countMentions(self, numberOfUsers: int, events: List[List[str]]) -> List[int]:
        back = [0]*numberOfUsers
        ans = [0]*numberOfUsers
        for kind, time, data in sorted(events, key=lambda e: (int(e[1]), e[0] == "MESSAGE")):
            t = int(time)
            if kind == "OFFLINE":
                back[int(data)] = t+60
            elif data in ("HERE", "ALL"):
                for i in range(numberOfUsers):
                    ans[i] += data == "ALL" or back[i] <= t
            else:
                for token in data.split():
                    ans[int(token[2:])] += 1
        return ans
