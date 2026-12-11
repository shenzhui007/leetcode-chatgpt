from typing import List


class Solution:
    def numFriendRequests(self, ages: List[int]) -> int:
        count = [0] * 121
        for age in ages:
            count[age] += 1
        prefix = count[:]
        for age in range(1, 121):
            prefix[age] += prefix[age - 1]

        answer = 0
        for age in range(15, 121):
            # Recipients are in (age/2 + 7, age], excluding the sender.
            answer += count[age] * (prefix[age] - prefix[age // 2 + 7] - 1)
        return answer
