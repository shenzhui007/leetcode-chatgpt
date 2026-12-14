from typing import List

class Solution:

    def findLHS(self, nums: List[int]) -> int:

        count = {}

        for num in nums:

            count[num] = count.get(num, 0) + 1

        

        longest = 0

        for num in count:

            if num+1 in count:

                longest = max(longest, count[num] + count[num+1])

        

        return longest
