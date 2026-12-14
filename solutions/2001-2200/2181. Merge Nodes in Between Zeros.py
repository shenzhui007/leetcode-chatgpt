from typing import Optional

class Solution:
    def mergeNodes(self, head: Optional['ListNode']) -> Optional['ListNode']:
        tail = head
        node = head.next
        total = 0
        while node:
            if node.val == 0:
                node.val = total
                tail.next = node
                tail = node
                total = 0
            else:
                total += node.val
            node = node.next
        return head.next
