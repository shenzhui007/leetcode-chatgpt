from collections import defaultdict

class UndergroundSystem:
    def __init__(self):
        self.active={}
        self.routes=defaultdict(lambda:[0,0])

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.active[id]=(stationName,t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        start,at=self.active.pop(id)
        route=self.routes[start,stationName]
        route[0]+=t-at
        route[1]+=1

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total,n=self.routes[startStation,endStation]
        return total/n
