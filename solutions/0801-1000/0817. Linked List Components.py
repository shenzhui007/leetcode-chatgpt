from typing import List, Optional

# Definition for a singly-linked list node is provided by LeetCode.


class Solution:
    def numComponents(self, head: Optional[ListNode], nums: List[int]) -> int:
        selected = set(nums)
        answer = 0
        while head:
            # Count the last node of each run of selected values.
            if head.val in selected and (head.next is None or head.next.val not in selected):
                answer += 1
            head = head.next
        return answer
