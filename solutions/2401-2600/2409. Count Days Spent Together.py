class Solution:
    def countDaysTogether(self, arriveAlice: str, leaveAlice: str,
                          arriveBob: str, leaveBob: str) -> int:
        month_days = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)

        def ordinal(date):
            month, day = map(int, date.split('-'))
            return sum(month_days[:month - 1]) + day

        start = max(ordinal(arriveAlice), ordinal(arriveBob))
        end = min(ordinal(leaveAlice), ordinal(leaveBob))
        return max(0, end - start + 1)
