from typing import List, Optional

class Solution:
    def createBinaryTree(self, descriptions: List[List[int]]) -> Optional['TreeNode']:
        nodes = {}
        children = set()

        def get(value):
            if value not in nodes:
                nodes[value] = TreeNode(value)
            return nodes[value]

        for parent_value, child_value, is_left in descriptions:
            parent, child = get(parent_value), get(child_value)
            if is_left:
                parent.left = child
            else:
                parent.right = child
            children.add(child_value)
        return next(node for value, node in nodes.items() if value not in children)
