class CustomStack:
    def __init__(self, maxSize: int):
        self.cap=maxSize
        self.a=[]
        self.inc=[]

    def push(self, x: int) -> None:
        if len(self.a)<self.cap:
            self.a.append(x)
            self.inc.append(0)

    def pop(self) -> int:
        if not self.a:
            return -1
        v=self.inc.pop()
        if self.inc:
            self.inc[-1]+=v
        return self.a.pop()+v

    def increment(self, k: int, val: int) -> None:
        if self.a:
            self.inc[min(k,len(self.a))-1]+=val
