from threading import Barrier, Semaphore
from typing import Callable


class H2O:
    def __init__(self):
        self.h = Semaphore(2)
        self.o = Semaphore(1)
        self.group = Barrier(3)

    def hydrogen(self, releaseHydrogen: Callable[[], None]) -> None:
        self.h.acquire()
        releaseHydrogen()
        self.group.wait()
        self.h.release()

    def oxygen(self, releaseOxygen: Callable[[], None]) -> None:
        self.o.acquire()
        releaseOxygen()
        self.group.wait()
        self.o.release()
