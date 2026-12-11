class Solution:
    def numberOfRounds(self, loginTime: str, logoutTime: str) -> int:
        def minutes(time):
            hour, minute = map(int, time.split(':'))
            return hour * 60 + minute
        start = minutes(loginTime)
        end = minutes(logoutTime)
        if end < start:
            end += 1440
        return max(0, end // 15 - (start + 14) // 15)
