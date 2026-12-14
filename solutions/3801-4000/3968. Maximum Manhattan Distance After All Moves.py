class Solution:
    def maxDistance(self, moves: str) -> int:
        return abs(moves.count("L")-moves.count("R"))+abs(moves.count("U")-moves.count("D"))+moves.count("_")
