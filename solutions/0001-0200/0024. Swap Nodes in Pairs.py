from typing import Optional

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # edge case: empty list or list with only one node
        if not head or not head.next:
            return head

        # initialize variables to keep track of the current and previous nodes
        curr = head
        prev = None
        next_node = head.next

        # loop through the list, swapping every two adjacent nodes
        while next_node:
            # update the pointers of the current and next nodes
            curr.next = next_node.next
            next_node.next = curr
            # update the pointers of the previous node
            if prev:
                prev.next = next_node
            else:
                # if prev is None, then curr is the new head of the list
                head = next_node
            # update the previous and current nodes
            prev = curr
            curr = curr.next
            # update the next node
            if curr:
                next_node = curr.next
            else:
                next_node = None

        return head
