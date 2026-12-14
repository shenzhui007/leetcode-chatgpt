class Solution:
    def minimumSteps(self, s: str) -> int:
        black = steps = 0
        for ball in s:
            if ball == "1":
                black += 1
            else:
                steps += black
        return steps
