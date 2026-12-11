from typing import Optional


class Solution:
    def lcaDeepestLeaves(self, root: Optional["TreeNode"]) -> Optional["TreeNode"]:
        result = {None:(0,None)}
        stack = [(root,False)]
        while stack:
            node,done = stack.pop()
            if node is None:
                continue
            if not done:
                stack.extend(((node,True),(node.right,False),(node.left,False)))
                continue
            lh,left = result.pop(node.left) if node.left else result[None]
            rh,right = result.pop(node.right) if node.right else result[None]
            ancestor = node if lh == rh else left if lh > rh else right
            result[node] = (1+max(lh,rh),ancestor)
        return result[root][1]
