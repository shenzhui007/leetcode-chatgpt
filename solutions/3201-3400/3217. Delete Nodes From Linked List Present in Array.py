from typing import List


class Solution:
    def modifiedList(self, nums: List[int], head):
        banned = set(nums)
        while head and head.val in banned:
            head = head.next
        node = head
        while node and node.next:
            if node.next.val in banned:
                node.next = node.next.next
            else:
                node = node.next
        return head
