from typing import Optional

class Solution:
    def longestZigZag(self, root: Optional[TreeNode]) -> int:
        stack=[(root,0,0)]
        ans=0
        while stack:
            node,l,r=stack.pop()
            if node is None:
                continue
            ans=max(ans,l,r)
            stack.append((node.left,r+1,0))
            stack.append((node.right,0,l+1))
        return ans
