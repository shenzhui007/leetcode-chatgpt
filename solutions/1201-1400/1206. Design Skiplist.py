from random import getrandbits


class _Node:
    def __init__(self, value, levels):
        self.value=value
        self.next=[None]*levels


class Skiplist:
    def __init__(self):
        self.levels=16
        self.head=_Node(-1,self.levels)

    def predecessors(self, target):
        prev=[None]*self.levels
        node=self.head
        for level in range(self.levels-1,-1,-1):
            while node.next[level] and node.next[level].value<target:
                node=node.next[level]
            prev[level]=node
        return prev

    def search(self, target: int) -> bool:
        node=self.predecessors(target)[0].next[0]
        return node is not None and node.value==target

    def add(self, num: int) -> None:
        prev=self.predecessors(num)
        height=1
        while height<self.levels and getrandbits(1):
            height+=1
        node=_Node(num,height)
        for level in range(height):
            node.next[level]=prev[level].next[level]
            prev[level].next[level]=node

    def erase(self, num: int) -> bool:
        prev=self.predecessors(num)
        node=prev[0].next[0]
        if node is None or node.value!=num:
            return False
        for level in range(len(node.next)):
            prev[level].next[level]=node.next[level]
        return True
