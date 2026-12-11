from typing import List

class Solution:
    def canFormArray(self, arr: List[int], pieces: List[List[int]]) -> bool:
        by_first = {piece[0]: piece for piece in pieces}
        offset = 0
        while offset < len(arr):
            piece = by_first.get(arr[offset])
            if piece is None or arr[offset:offset + len(piece)] != piece:
                return False
            offset += len(piece)
        return True
