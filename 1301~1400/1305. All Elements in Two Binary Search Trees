from heapq import merge
from typing import List, Optional


class Solution:
    def getAllElements(self, root1: Optional["TreeNode"], root2: Optional["TreeNode"]) -> List[int]:
        def inorder(node):
            stack=[]
            while stack or node:
                while node:
                    stack.append(node)
                    node=node.left
                node=stack.pop()
                yield node.val
                node=node.right

        return list(merge(inorder(root1),inorder(root2)))
