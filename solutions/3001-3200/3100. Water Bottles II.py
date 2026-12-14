class Solution:
    def maxBottlesDrunk(self, numBottles: int, numExchange: int) -> int:
        drunk = empty = numBottles
        while empty >= numExchange:
            empty -= numExchange - 1
            drunk += 1
            numExchange += 1
        return drunk
