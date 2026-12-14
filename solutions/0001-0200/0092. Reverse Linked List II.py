from typing import Optional

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        # Edge case: empty list or singleton list
        if not head or not head.next:
            return head

        # Edge case: left and right are equal
        if left == right:
            return head

        # Find the node before the start of the reverse section
        before_start = None
        current = head
        for _ in range(left - 1):
            before_start = current
            current = current.next

        # Reverse the section between left and right
        start = current
        next_node = start.next
        for _ in range(right - left):
            temp = next_node.next
            next_node.next = current
            current = next_node
            next_node = temp

        # Connect the reversed section with the rest of the list
        if before_start:
            before_start.next = current
        else:
            head = current
        start.next = next_node

        return head
