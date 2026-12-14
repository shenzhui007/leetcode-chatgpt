from typing import Optional


class Solution:
    def removeLeafNodes(self, root: Optional["TreeNode"], target: int) -> Optional["TreeNode"]:
        if root is None:
            return None
        stack=[(root,None,False,False)]
        while stack:
            node,parent,left,done=stack.pop()
            if not done:
                stack.append((node,parent,left,True))
                if node.right:
                    stack.append((node.right,node,False,False))
                if node.left:
                    stack.append((node.left,node,True,False))
            elif node.val==target and node.left is None and node.right is None:
                if parent is None:
                    return None
                if left:
                    parent.left=None
                else:
                    parent.right=None
        return root
