class Solution:
    def minMoves(self, sx: int, sy: int, tx: int, ty: int) -> int:
        steps = 0
        while tx >= sx and ty >= sy:
            if (tx, ty) == (sx, sy):
                return steps
            if tx == ty:
                if not tx or (sx and sy):
                    return -1
                if sx:
                    ty = 0
                else:
                    tx = 0
                steps += 1
                continue
            if tx < ty:
                tx, ty = ty, tx
                sx, sy = sy, sx
            if tx >= 2*ty:
                if tx%2:
                    return -1
                tx //= 2
            else:
                tx -= ty
            steps += 1
        return -1
