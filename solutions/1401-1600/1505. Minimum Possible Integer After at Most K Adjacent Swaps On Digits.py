from collections import deque

class Solution:
    def minInteger(self, num: str, k: int) -> str:
        size = len(num)
        positions = [deque() for _ in range(10)]
        for index, digit in enumerate(num):
            positions[int(digit)].append(index)

        removed = [0] * (size + 1)

        def count_before(index):
            count = 0
            while index:
                count += removed[index]
                index -= index & -index
            return count

        def mark(index):
            index += 1
            while index <= size:
                removed[index] += 1
                index += index & -index

        result = []
        for _ in range(size):
            for digit, queue in enumerate(positions):
                if queue:
                    index = queue[0]
                    swaps = index - count_before(index)
                    if swaps <= k:
                        k -= swaps
                        result.append(str(digit))
                        mark(queue.popleft())
                        break
        return ''.join(result)
