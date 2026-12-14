class Solution:
    def buddyStrings(self, s: str, goal: str) -> bool:
        if len(s) != len(goal):
            return False
        if s == goal:
            return len(set(s)) < len(s)
        differences = []
        for a, b in zip(s, goal):
            if a != b:
                differences.append((a, b))
                if len(differences) > 2:
                    return False
        return len(differences) == 2 and differences[0] == differences[1][::-1]
