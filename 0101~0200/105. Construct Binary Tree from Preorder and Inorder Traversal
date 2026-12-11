from typing import List, Optional


class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not preorder:
            return None

        root = TreeNode(preorder[0])
        stack = [root]
        index = 0
        for i in range(1, len(preorder)):
            node = TreeNode(preorder[i])
            if stack[-1].val != inorder[index]:
                stack[-1].left = node
            else:
                # Inorder visits each parent just before its right subtree.
                while stack and stack[-1].val == inorder[index]:
                    parent = stack.pop()
                    index += 1
                parent.right = node
            stack.append(node)
        return root
