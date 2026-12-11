from typing import List

class Solution:
    def minimumRefill(self, plants: List[int], capacityA: int, capacityB: int) -> int:
        left, right = 0, len(plants) - 1
        alice, bob = capacityA, capacityB
        refills = 0
        while left < right:
            if alice < plants[left]:
                alice = capacityA
                refills += 1
            if bob < plants[right]:
                bob = capacityB
                refills += 1
            alice -= plants[left]
            bob -= plants[right]
            left += 1
            right -= 1
        if left == right and max(alice, bob) < plants[left]:
            refills += 1
        return refills
