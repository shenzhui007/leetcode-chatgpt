from datetime import date


class Solution:
    def dayOfYear(self, date_string: str) -> int:
        day=date.fromisoformat(date_string)
        return (day-date(day.year,1,1)).days+1
