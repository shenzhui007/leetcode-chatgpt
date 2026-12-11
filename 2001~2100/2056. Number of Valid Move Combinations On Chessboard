from typing import List

class Solution:
    def countCombinations(self, pieces: List[str], positions: List[List[int]]) -> int:
        orthogonal = ((1,0),(-1,0),(0,1),(0,-1))
        diagonal = ((1,1),(1,-1),(-1,1),(-1,-1))
        choices = []
        for piece,(r,c) in zip(pieces,positions):
            if piece == 'rook':
                directions = orthogonal
            elif piece == 'bishop':
                directions = diagonal
            else:
                directions = orthogonal+diagonal
            masks = []
            for dr,dc in ((0,0),)+directions:
                for steps in range(1,8):
                    if not (1 <= r+dr*steps <= 8 and 1 <= c+dc*steps <= 8):
                        break
                    mask = 0
                    for t in range(1,8):
                        d = min(t,steps)
                        square = (r+dr*d-1)*8+c+dc*d-1
                        mask |= 1<<((t-1)*64+square)
                    masks.append(mask)
                    if not dr and not dc:
                        break
            choices.append(masks)
        choices.sort(key=len)

        def search(i,occupied):
            if i == len(choices):
                return 1
            return sum(search(i+1,occupied|mask) for mask in choices[i] if not occupied & mask)

        return search(0,0)
