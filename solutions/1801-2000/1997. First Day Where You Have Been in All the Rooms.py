from typing import List

class Solution:
    def firstDayBeenInAllRooms(self, nextVisit: List[int]) -> int:
        mod = 10**9+7
        days = [0]*len(nextVisit)
        for i in range(1,len(nextVisit)):
            days[i] = (2*days[i-1]-days[nextVisit[i-1]]+2)%mod
        return days[-1]
