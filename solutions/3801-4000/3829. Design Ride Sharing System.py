from typing import List


class RideSharingSystem:
    def __init__(self):
        from collections import OrderedDict, deque
        self.riders = OrderedDict()
        self.drivers = deque()

    def addRider(self, riderId: int) -> None:
        self.riders[riderId] = None

    def addDriver(self, driverId: int) -> None:
        self.drivers.append(driverId)

    def matchDriverWithRider(self) -> List[int]:
        if not self.riders or not self.drivers:
            return [-1, -1]
        return [self.drivers.popleft(), self.riders.popitem(last=False)[0]]

    def cancelRider(self, riderId: int) -> None:
        self.riders.pop(riderId, None)
