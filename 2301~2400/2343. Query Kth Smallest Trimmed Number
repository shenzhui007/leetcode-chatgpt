from typing import List

class Solution:
    def smallestTrimmedNumbers(self, nums: List[str], queries: List[List[int]]) -> List[int]:
        sequence = list(range(len(nums)))
        answer = [0] * len(queries)
        previous = 0
        for index, (rank, trim) in sorted(enumerate(queries), key=lambda item: item[1][1]):
            for depth in range(previous + 1, trim + 1):
                buckets = [[] for _ in range(10)]
                for i in sequence:
                    buckets[int(nums[i][-depth])].append(i)
                sequence = [i for bucket in buckets for i in bucket]
            answer[index] = sequence[rank - 1]
            previous = trim
        return answer
