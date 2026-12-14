from typing import Optional

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertionSortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head
        
        dummy = ListNode(-1)
        dummy.next = head
        
        prev = head
        curr = head.next
        
        while curr:
            if prev.val <= curr.val:
                prev = curr
                curr = curr.next
            else:
                prev.next = curr.next
                node = dummy
                while node.next.val < curr.val:
                    node = node.next
                curr.next = node.next
                node.next = curr
                curr = prev.next
        
        return dummy.next
