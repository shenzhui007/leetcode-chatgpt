from collections import defaultdict
from heapq import heappop, heappush
from typing import List


class Twitter:
    def __init__(self):
        self.clock = 0
        self.posts = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.clock += 1
        self.posts[userId].append((self.clock,tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []
        for author in self.following[userId] | {userId}:
            posts = self.posts[author]
            if posts:
                time,tweet = posts[-1]
                heappush(heap,(-time,tweet,author,len(posts)-1))
        result = []
        while heap and len(result)<10:
            _,tweet,author,index = heappop(heap)
            result.append(tweet)
            if index:
                time,prev=self.posts[author][index-1]
                heappush(heap,(-time,prev,author,index-1))
        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
