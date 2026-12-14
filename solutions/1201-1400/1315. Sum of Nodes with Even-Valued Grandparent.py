from typing import Optional


class Solution:
    def sumEvenGrandparent(self, root: Optional["TreeNode"]) -> int:
        stack=[(root,False,False)]
        total=0
        while stack:
            node,parent_even,grand_even=stack.pop()
            if node is None:
                continue
            if grand_even:
                total+=node.val
            even=node.val%2==0
            stack.append((node.left,even,parent_even))
            stack.append((node.right,even,parent_even))
        return total
