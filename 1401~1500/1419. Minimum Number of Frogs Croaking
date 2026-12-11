class Solution:
    def minNumberOfFrogs(self, croakOfFrogs: str) -> int:
        stages = {letter: i for i, letter in enumerate('croak')}
        waiting = [0] * 4
        active = peak = 0
        for letter in croakOfFrogs:
            stage = stages[letter]
            if stage == 0:
                active += 1
                peak = max(peak, active)
            else:
                if waiting[stage - 1] == 0:
                    return -1
                waiting[stage - 1] -= 1
            if stage < 4:
                waiting[stage] += 1
            else:
                active -= 1
        return peak if active == 0 else -1
