from typing import List
from collections import defaultdict
from bisect import insort, bisect_left, bisect_right

class TweetCounts:
    def __init__(self):
        self.times=defaultdict(list)

    def recordTweet(self, tweetName: str, time: int) -> None:
        insort(self.times[tweetName],time)

    def getTweetCountsPerFrequency(self, freq: str, tweetName: str, startTime: int, endTime: int) -> List[int]:
        step={'minute':60,'hour':3600,'day':86400}[freq]
        a=self.times[tweetName]
        return [bisect_right(a,min(t+step-1,endTime))-bisect_left(a,t)
                for t in range(startTime,endTime+1,step)]
