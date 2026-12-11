from typing import List


class Solution:
    def maximumSum(self, arr: List[int]) -> int:
        keep=answer=arr[0]
        remove=float("-inf")
        for value in arr[1:]:
            remove=max(remove+value,keep)
            keep=max(value,keep+value)
            answer=max(answer,keep,remove)
        return answer
