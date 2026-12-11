class Solution:
    def minCostSetTime(self, startAt: int, moveCost: int, pushCost: int, targetSeconds: int) -> int:
        minutes, seconds = divmod(targetSeconds, 60)
        best = float('inf')
        for minute, second in ((minutes, seconds), (minutes - 1, seconds + 60)):
            if not (0 <= minute <= 99 and 0 <= second <= 99):
                continue
            position = startAt
            cost = 0
            for char in str(100 * minute + second):
                digit = int(char)
                cost += pushCost
                if position != digit:
                    cost += moveCost
                    position = digit
            best = min(best, cost)
        return best
