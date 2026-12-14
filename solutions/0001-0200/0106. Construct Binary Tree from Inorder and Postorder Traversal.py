from typing import List, Optional


class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        if not postorder:
            return None

        root = TreeNode(postorder[-1])
        stack = [root]
        index = len(inorder) - 1
        # Reversed postorder visits the root, then the right and left subtrees.
        for i in range(len(postorder) - 2, -1, -1):
            node = TreeNode(postorder[i])
            if stack[-1].val != inorder[index]:
                stack[-1].right = node
            else:
                while stack and stack[-1].val == inorder[index]:
                    parent = stack.pop()
                    index -= 1
                parent.left = node
            stack.append(node)
        return root
