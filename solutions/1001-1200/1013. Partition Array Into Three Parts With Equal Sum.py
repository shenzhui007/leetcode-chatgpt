from typing import List


class Solution:
    def canThreePartsEqualSum(self, arr: List[int]) -> bool:
        total = sum(arr)
        if total % 3:
            return False
        target = total // 3
        running = parts = 0
        for i in range(len(arr)-1):
            running += arr[i]
            if running == target:
                parts += 1
                running = 0
                if parts == 2:
                    return True
        return False
