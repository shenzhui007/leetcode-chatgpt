from typing import Optional

class Solution:
    def pairSum(self, head: Optional['ListNode']) -> int:
        values = []
        while head:
            values.append(head.val)
            head = head.next
        return max(values[i] + values[-1 - i] for i in range(len(values) // 2))
