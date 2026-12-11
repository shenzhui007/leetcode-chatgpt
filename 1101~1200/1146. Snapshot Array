from bisect import bisect_right


class SnapshotArray:
    def __init__(self, length: int):
        self.version=0
        self.history=[[(0,0)] for _ in range(length)]

    def set(self, index: int, val: int) -> None:
        entries=self.history[index]
        if entries[-1][0]==self.version:
            entries[-1]=(self.version,val)
        else:
            entries.append((self.version,val))

    def snap(self) -> int:
        self.version+=1
        return self.version-1

    def get(self, index: int, snap_id: int) -> int:
        entries=self.history[index]
        i=bisect_right(entries,(snap_id,float("inf")))
        return entries[i-1][1]
