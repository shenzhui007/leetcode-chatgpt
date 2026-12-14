from typing import List, Optional


class Solution:
    def nextLargerNodes(self, head: Optional["ListNode"]) -> List[int]:
        answer = []
        stack = []
        while head:
            while stack and stack[-1][1] < head.val:
                i, _ = stack.pop()
                answer[i] = head.val
            stack.append((len(answer), head.val))
            answer.append(0)
            head = head.next
        return answer
