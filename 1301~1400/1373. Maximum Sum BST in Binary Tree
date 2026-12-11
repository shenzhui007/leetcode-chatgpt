from typing import Optional

class Solution:
    def maxSumBST(self, root: Optional[TreeNode]) -> int:
        ans=0
        stack=[(root,False)]
        data={None:(float('inf'),-float('inf'),0)}
        while stack:
            node,ready=stack.pop()
            if node is None:
                continue
            if not ready:
                stack.extend(((node,True),(node.right,False),(node.left,False)))
                continue
            l=data[node.left]
            r=data[node.right]
            if l and r and l[1]<node.val<r[0]:
                total=l[2]+r[2]+node.val
                data[node]=(min(l[0],node.val),max(r[1],node.val),total)
                ans=max(ans,total)
            else:
                data[node]=None
        return ans
