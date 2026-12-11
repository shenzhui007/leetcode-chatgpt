from typing import List, Optional

class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional['ListNode']) -> List[int]:
        previous,node = head,head.next
        i = 1
        first = last = -1
        closest = float('inf')
        while node and node.next:
            a,b,c = previous.val,node.val,node.next.val
            if a < b > c or a > b < c:
                if first == -1:
                    first = i
                else:
                    closest = min(closest,i-last)
                last = i
            previous,node = node,node.next
            i += 1
        if first == last:
            return [-1,-1]
        return [closest,last-first]
