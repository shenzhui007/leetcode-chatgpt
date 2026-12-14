class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        differences = []
        for a, b in zip(s1, s2):
            if a != b:
                differences.append((a, b))
                if len(differences) > 2:
                    return False
        return not differences or (len(differences) == 2 and differences[0] == differences[1][::-1])
