from datetime import date


class Solution:
    def dayOfTheWeek(self, day: int, month: int, year: int) -> str:
        weekdays=("Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday")
        return weekdays[date(year,month,day).weekday()]
