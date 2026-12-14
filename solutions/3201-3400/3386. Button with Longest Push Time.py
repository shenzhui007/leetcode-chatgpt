from typing import List


class Solution:
    def buttonWithLongestTime(self, events: List[List[int]]) -> int:
        prev = longest = 0
        for button, time in events:
            duration = time - prev
            if duration > longest or duration == longest and button < answer:
                longest, answer = duration, button
            prev = time
        return answer
