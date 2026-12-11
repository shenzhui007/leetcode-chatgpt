from collections import Counter,deque
from typing import List


class Solution:
    def watchedVideosByFriends(self, watchedVideos: List[List[str]], friends: List[List[int]], id: int, level: int) -> List[str]:
        queue=deque([id])
        seen={id}
        for _ in range(level):
            for _ in range(len(queue)):
                node=queue.popleft()
                for friend in friends[node]:
                    if friend not in seen:
                        seen.add(friend)
                        queue.append(friend)
        count=Counter(video for person in queue for video in watchedVideos[person])
        return sorted(count,key=lambda v:(count[v],v))
