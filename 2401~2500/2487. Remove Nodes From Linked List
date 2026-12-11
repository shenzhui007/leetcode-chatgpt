from typing import Optional

class Solution:
    def removeNodes(self, head: Optional['ListNode']) -> Optional['ListNode']:
        tail = None
        while head:
            following = head.next
            head.next = tail
            tail, head = head, following

        result = None
        while tail:
            following = tail.next
            if result is None or tail.val >= result.val:
                tail.next = result
                result = tail
            tail = following
        return result
