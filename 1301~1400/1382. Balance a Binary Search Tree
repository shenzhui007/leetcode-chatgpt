from typing import Optional

class Solution:
    def balanceBST(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        vals=[]
        stack=[]
        node=root
        while stack or node:
            while node:
                stack.append(node)
                node=node.left
            node=stack.pop()
            vals.append(node.val)
            node=node.right
        def build(l,r):
            if l>=r:
                return None
            m=(l+r)//2
            return TreeNode(vals[m],build(l,m),build(m+1,r))
        return build(0,len(vals))
