class _Bucket:
    def __init__(self, count):
        self.count=count
        self.keys=set()
        self.prev=self.next=None


class AllOne:
    def __init__(self):
        self.head=_Bucket(0)
        self.tail=_Bucket(0)
        self.head.next=self.tail
        self.tail.prev=self.head
        self.buckets={}

    def insert(self, left, count):
        node=_Bucket(count)
        node.prev,node.next=left,left.next
        left.next.prev=node
        left.next=node
        return node

    def remove_empty(self,node):
        if not node.keys:
            node.prev.next=node.next
            node.next.prev=node.prev

    def inc(self, key: str) -> None:
        old=self.buckets.get(key,self.head)
        count=old.count+1
        node=old.next
        if node is self.tail or node.count!=count:
            node=self.insert(old,count)
        node.keys.add(key)
        self.buckets[key]=node
        if old is not self.head:
            old.keys.remove(key)
            self.remove_empty(old)

    def dec(self, key: str) -> None:
        old=self.buckets[key]
        if old.count==1:
            del self.buckets[key]
        else:
            node=old.prev
            if node is self.head or node.count!=old.count-1:
                node=self.insert(node,old.count-1)
            node.keys.add(key)
            self.buckets[key]=node
        old.keys.remove(key)
        self.remove_empty(old)

    def getMaxKey(self) -> str:
        return next(iter(self.tail.prev.keys),"") if self.tail.prev is not self.head else ""

    def getMinKey(self) -> str:
        return next(iter(self.head.next.keys),"") if self.head.next is not self.tail else ""
