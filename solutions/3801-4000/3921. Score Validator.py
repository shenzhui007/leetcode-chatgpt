from typing import List


class Solution:
    def scoreValidator(self, events: List[str]) -> List[int]:
        score = wickets = 0
        for e in events:
            if e == "W":
                wickets += 1
                if wickets == 10:
                    break
            else:
                score += int(e) if e.isdigit() else 1
        return [score, wickets]
