from typing import Optional


class Solution:
    def removeZeroSumSublists(self, head: Optional["ListNode"]) -> Optional["ListNode"]:
        dummy=ListNode(0,head)
        last={}
        prefix=0
        node=dummy
        while node:
            prefix+=node.val
            last[prefix]=node
            node=node.next
        node=dummy
        prefix=0
        while node:
            prefix+=node.val
            node.next=last[prefix].next
            node=node.next
        return dummy.next
