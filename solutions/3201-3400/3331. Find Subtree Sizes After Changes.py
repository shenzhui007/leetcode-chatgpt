from typing import List


class Solution:
    def findSubtreeSizes(self, parent: List[int], s: str) -> List[int]:
        children = [[] for _ in parent]
        for i in range(1, len(parent)):
            children[parent[i]].append(i)
        size = [1] * len(parent)
        path = {}
        stack = [0]
        while stack:
            i = stack.pop()
            if i >= 0:
                path.setdefault(s[i], []).append(i)
                stack.append(~i)
                stack.extend(children[i])
            else:
                u = ~i
                same = path[s[u]]
                same.pop()
                if u:
                    size[same[-1] if same else parent[u]] += size[u]
        return size
