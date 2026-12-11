from bisect import bisect_left, bisect_right

class RangeModule:
    def __init__(self):
        self.ends=[]

    def addRange(self, left: int, right: int) -> None:
        i=bisect_left(self.ends,left)
        j=bisect_right(self.ends,right)
        self.ends[i:j]=([left] if i%2==0 else [])+([right] if j%2==0 else [])

    def queryRange(self, left: int, right: int) -> bool:
        i=bisect_right(self.ends,left)
        j=bisect_left(self.ends,right)
        return i==j and i%2==1

    def removeRange(self, left: int, right: int) -> None:
        i=bisect_left(self.ends,left)
        j=bisect_right(self.ends,right)
        self.ends[i:j]=([left] if i%2 else [])+([right] if j%2 else [])
