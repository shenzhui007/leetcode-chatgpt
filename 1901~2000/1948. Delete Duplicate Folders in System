from collections import Counter
from typing import List

class Solution:
    def deleteDuplicateFolder(self, paths: List[List[str]]) -> List[List[str]]:
        children = [{}]
        for path in paths:
            node = 0
            for name in path:
                if name not in children[node]:
                    children[node][name] = len(children)
                    children.append({})
                node = children[node][name]

        signatures = [0] * len(children)
        ids = {}
        counts = Counter()
        for node in range(len(children)-1,0,-1):
            if not children[node]:
                continue
            key = tuple(sorted((name,signatures[child])
                               for name,child in children[node].items()))
            signatures[node] = ids.setdefault(key,len(ids)+1)
            counts[signatures[node]] += 1

        answer = []
        stack = [(0,[])]
        while stack:
            node,path = stack.pop()
            if signatures[node] and counts[signatures[node]] > 1:
                continue
            if node:
                answer.append(path)
            for name,child in children[node].items():
                stack.append((child,path+[name]))
        return answer
