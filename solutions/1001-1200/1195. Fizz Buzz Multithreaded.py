from threading import Condition
from typing import Callable


class FizzBuzz:
    def __init__(self, n: int):
        self.n=n
        self.current=1
        self.condition=Condition()

    def run(self, predicate, output):
        while True:
            with self.condition:
                self.condition.wait_for(lambda: self.current>self.n or predicate(self.current))
                if self.current>self.n:
                    return
                output(self.current)
                self.current+=1
                self.condition.notify_all()

    def fizz(self, printFizz: Callable[[], None]) -> None:
        self.run(lambda x:x%3==0 and x%5!=0,lambda _:printFizz())

    def buzz(self, printBuzz: Callable[[], None]) -> None:
        self.run(lambda x:x%5==0 and x%3!=0,lambda _:printBuzz())

    def fizzbuzz(self, printFizzBuzz: Callable[[], None]) -> None:
        self.run(lambda x:x%15==0,lambda _:printFizzBuzz())

    def number(self, printNumber: Callable[[int], None]) -> None:
        self.run(lambda x:x%3!=0 and x%5!=0,printNumber)
