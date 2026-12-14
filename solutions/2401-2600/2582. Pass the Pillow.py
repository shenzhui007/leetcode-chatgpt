class Solution:
    def passThePillow(self, n: int, time: int) -> int:
        trips, steps = divmod(time, n - 1)
        return n - steps if trips % 2 else 1 + steps
