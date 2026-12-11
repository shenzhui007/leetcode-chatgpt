from typing import List


class Solution:
    def findTheCity(self, n: int, edges: List[List[int]], distanceThreshold: int) -> int:
        dist=[[float("inf")]*n for _ in range(n)]
        for i in range(n):
            dist[i][i]=0
        for a,b,weight in edges:
            dist[a][b]=dist[b][a]=weight
        for k in range(n):
            middle=dist[k]
            for i,row in enumerate(dist):
                first=row[k]
                if first>distanceThreshold:
                    continue
                for j in range(n):
                    if first+middle[j]<row[j]:
                        row[j]=first+middle[j]
        return min(range(n),key=lambda i:(sum(d<=distanceThreshold for d in dist[i]),-i))
