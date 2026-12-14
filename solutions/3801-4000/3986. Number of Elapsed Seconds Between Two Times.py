class Solution:
    def secondsBetweenTimes(self, startTime: str, endTime: str) -> int:
        def seconds(t):
            h, m, s = map(int, t.split(":"))
            return 3600*h+60*m+s
        return seconds(endTime)-seconds(startTime)
