from typing import List

class Solution:
    def constructDistancedSequence(self, n: int) -> List[int]:
        sequence = [0] * (2 * n - 1)

        def search(index, used):
            while index < len(sequence) and sequence[index]:
                index += 1
            if index == len(sequence):
                return True
            for value in range(n, 0, -1):
                if used & (1 << value):
                    continue
                other = index if value == 1 else index + value
                if other >= len(sequence) or sequence[other]:
                    continue
                sequence[index] = sequence[other] = value
                if search(index + 1, used | (1 << value)):
                    return True
                sequence[index] = sequence[other] = 0
            return False

        search(0, 0)
        return sequence
