from typing import Optional

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # Edge case: if one of the lists is empty, return the other one
        if not list1:
            return list2
        if not list2:
            return list1

        # Initialize the head of the merged list with the smaller value between the two lists
        if list1.val < list2.val:
            head = list1
            list1 = list1.next
        else:
            head = list2
            list2 = list2.next

        # Initialize the current node of the merged list with the head
        current_node = head

        # Iterate over the two lists, adding the smaller value between the two to the merged list
        while list1 and list2:
            if list1.val < list2.val:
                current_node.next = list1
                list1 = list1.next
            else:
                current_node.next = list2
                list2 = list2.next
            current_node = current_node.next

        # Append the remaining elements of the non-empty list to the merged list
        if list1:
            current_node.next = list1
        else:
            current_node.next = list2

        # Return the head of the merged list
        return head
