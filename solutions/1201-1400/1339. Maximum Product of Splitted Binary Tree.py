from typing import Optional


class Solution:
    def maxProduct(self, root: Optional["TreeNode"]) -> int:
        sums={}
        stack=[(root,False)]
        while stack:
            node,done=stack.pop()
            if node is None:
                continue
            if not done:
                stack.extend(((node,True),(node.right,False),(node.left,False)))
            else:
                sums[node]=node.val+sums.get(node.left,0)+sums.get(node.right,0)
        total=sums[root]
        return max(value*(total-value) for value in sums.values())%(10**9+7)
