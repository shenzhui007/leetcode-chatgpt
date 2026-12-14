from typing import Optional

class Solution:
    def deleteMiddle(self, head: Optional['ListNode']) -> Optional['ListNode']:
        if not head or not head.next:
            return None
        previous = head
        fast = head.next.next
        while fast and fast.next:
            previous = previous.next
            fast = fast.next.next
        previous.next = previous.next.next
        return head
