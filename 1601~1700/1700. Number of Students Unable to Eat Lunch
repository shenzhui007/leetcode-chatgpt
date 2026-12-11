from typing import List

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        ones = sum(students)
        remaining = [len(students) - ones, ones]
        for kind in sandwiches:
            if remaining[kind] == 0:
                break
            remaining[kind] -= 1
        return sum(remaining)
