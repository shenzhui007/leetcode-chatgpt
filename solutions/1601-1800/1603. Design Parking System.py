class ParkingSystem:
    def __init__(self, big: int, medium: int, small: int):
        self.spaces = [big, medium, small]

    def addCar(self, carType: int) -> bool:
        index = carType - 1
        if self.spaces[index] == 0:
            return False
        self.spaces[index] -= 1
        return True
