from typing import Optional


class Solution:
    def btreeGameWinningMove(self, root: Optional["TreeNode"], n: int, x: int) -> bool:
        stack=[root]
        while stack:
            node=stack.pop()
            if node.val==x:
                break
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)

        def count(start):
            total=0
            stack=[start] if start else []
            while stack:
                cur=stack.pop()
                total+=1
                if cur.left:
                    stack.append(cur.left)
                if cur.right:
                    stack.append(cur.right)
            return total

        left,right=count(node.left),count(node.right)
        return max(left,right,n-1-left-right)>n//2
