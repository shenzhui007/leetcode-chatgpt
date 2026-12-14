from typing import Optional

class Solution:
    def minimumOperations(self, root: Optional['TreeNode']) -> int:
        level = [root]
        answer = 0
        while level:
            values = [node.val for node in level]
            permutation = sorted(range(len(values)), key=values.__getitem__)
            visited = bytearray(len(values))
            for start in range(len(values)):
                if visited[start]:
                    continue
                length = 0
                index = start
                while not visited[index]:
                    visited[index] = 1
                    index = permutation[index]
                    length += 1
                answer += length - 1
            level = [child for node in level for child in (node.left, node.right) if child]
        return answer
