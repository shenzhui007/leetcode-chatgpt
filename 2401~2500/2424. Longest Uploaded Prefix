class LUPrefix:
    def __init__(self, n: int):
        self.uploaded = bytearray(n + 2)
        self.next_video = 1

    def upload(self, video: int) -> None:
        self.uploaded[video] = 1
        while self.uploaded[self.next_video]:
            self.next_video += 1

    def longest(self) -> int:
        return self.next_video - 1
