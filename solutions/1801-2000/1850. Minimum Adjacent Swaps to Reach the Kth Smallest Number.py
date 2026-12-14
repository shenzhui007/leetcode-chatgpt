class Solution:
    def getMinSwaps(self, num: str, k: int) -> int:
        target = list(num)
        for _ in range(k):
            pivot = len(target) - 2
            while target[pivot] >= target[pivot + 1]:
                pivot -= 1
            successor = len(target) - 1
            while target[successor] <= target[pivot]:
                successor -= 1
            target[pivot], target[successor] = target[successor], target[pivot]
            target[pivot + 1:] = reversed(target[pivot + 1:])
        source = list(num)
        swaps = 0
        for i, char in enumerate(target):
            j = source.index(char, i)
            swaps += j - i
            source[i:j + 1] = [source[j]] + source[i:j]
        return swaps
