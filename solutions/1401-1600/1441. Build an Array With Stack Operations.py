from typing import List

class Solution:
    def buildArray(self, target: List[int], n: int) -> List[str]:
        operations = []
        value = 1
        for wanted in target:
            while value < wanted:
                operations.extend(('Push', 'Pop'))
                value += 1
            operations.append('Push')
            value += 1
        return operations
