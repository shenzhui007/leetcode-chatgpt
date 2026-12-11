from typing import List

class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        departures = {start for start, _ in paths}
        return next(end for _, end in paths if end not in departures)
