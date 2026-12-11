from typing import Optional

class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        first = head
        for _ in range(k - 1):
            first = first.next
        last = head
        scan = first
        while scan.next:
            scan = scan.next
            last = last.next
        first.val, last.val = last.val, first.val
        return head
