from math import gcd
from typing import Optional


class Solution:
    def insertGreatestCommonDivisors(self, head: Optional['ListNode']) -> Optional['ListNode']:
        node = head
        while node and node.next:
            following = node.next
            node.next = ListNode(gcd(node.val, following.val), following)
            node = following
        return head
