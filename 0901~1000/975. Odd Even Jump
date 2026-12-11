from typing import List


class Solution:
    def oddEvenJumps(self, arr: List[int]) -> int:
        n = len(arr)

        def next_indices(indices):
            stack = []
            result = [-1] * n
            for i in indices:
                while stack and stack[-1] < i:
                    result[stack.pop()] = i
                stack.append(i)
            return result

        higher = next_indices(sorted(range(n), key=lambda i: (arr[i], i)))
        lower = next_indices(sorted(range(n), key=lambda i: (-arr[i], i)))
        odd = [False] * n
        even = [False] * n
        odd[-1] = even[-1] = True
        for i in range(n - 2, -1, -1):
            if higher[i] != -1:
                odd[i] = even[higher[i]]
            if lower[i] != -1:
                even[i] = odd[lower[i]]
        return sum(odd)
