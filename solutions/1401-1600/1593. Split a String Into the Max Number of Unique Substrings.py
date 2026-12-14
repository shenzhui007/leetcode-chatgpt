class Solution:
    def maxUniqueSplit(self, s: str) -> int:
        used = set()
        best = 0
        size = len(s)

        def visit(start):
            nonlocal best
            if len(used) + size - start <= best:
                return
            if start == size:
                best = len(used)
                return
            for end in range(start + 1, size + 1):
                part = s[start:end]
                if part not in used:
                    used.add(part)
                    visit(end)
                    used.remove(part)

        visit(0)
        return best
