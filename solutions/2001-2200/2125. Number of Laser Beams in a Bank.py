from typing import List

class Solution:
    def numberOfBeams(self, bank: List[str]) -> int:
        previous = total = 0
        for row in bank:
            devices = row.count('1')
            if devices:
                total += previous * devices
                previous = devices
        return total
