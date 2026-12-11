class Solution:
    def angleClock(self, hour: int, minutes: int) -> float:
        d=abs((hour%12)*30+minutes*0.5-minutes*6)
        return min(d,360-d)
