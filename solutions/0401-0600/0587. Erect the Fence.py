from typing import List


class Solution:
    def outerTrees(self, trees: List[List[int]]) -> List[List[int]]:
        points=sorted(map(tuple,trees))
        def cross(a,b,c):
            return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])

        def hull(sequence):
            stack=[]
            for point in sequence:
                while len(stack)>=2 and cross(stack[-2],stack[-1],point)<0:
                    stack.pop()
                stack.append(point)
            return stack

        return [list(p) for p in set(hull(points)+hull(reversed(points)))]
