class Solution:
    def reinitializePermutation(self, n: int) -> int:
        if n == 2:
            return 1
        index = 2
        steps = 1
        while index != 1:
            index = 2 * index % (n - 1)
            steps += 1
        return steps
