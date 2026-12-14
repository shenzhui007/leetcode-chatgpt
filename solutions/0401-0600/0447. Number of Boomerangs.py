from typing import List

class Solution:
    def numberOfBoomerangs(self, points: List[List[int]]) -> int:
        n = len(points)
        count = 0

        for i in range(n):
            dist_dict = {}
            for j in range(n):
                if i != j:
                    dist = (points[i][0]-points[j][0])**2 + (points[i][1]-points[j][1])**2
                    if dist in dist_dict:
                        dist_dict[dist] += 1
                    else:
                        dist_dict[dist] = 1

            for key in dist_dict:
                count += dist_dict[key] * (dist_dict[key]-1)

        return count
