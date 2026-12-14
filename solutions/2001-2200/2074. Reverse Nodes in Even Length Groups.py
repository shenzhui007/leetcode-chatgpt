from typing import Optional

class Solution:
    def reverseEvenLengthGroups(self, head: Optional['ListNode']) -> Optional['ListNode']:
        tail = head
        group_size = 2
        while tail and tail.next:
            start = tail.next
            after = start
            length = 0
            while after and length < group_size:
                after = after.next
                length += 1

            node = start
            if length % 2 == 0:
                previous = after
                for _ in range(length):
                    following = node.next
                    node.next = previous
                    previous, node = node, following
                tail.next = previous
                tail = start
            else:
                for _ in range(length):
                    tail = tail.next
            group_size += 1
        return head
