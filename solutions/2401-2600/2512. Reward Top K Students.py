from typing import List

class Solution:
    def topStudents(self, positive_feedback: List[str], negative_feedback: List[str],
                    report: List[str], student_id: List[int], k: int) -> List[int]:
        points = dict.fromkeys(positive_feedback, 3)
        points.update(dict.fromkeys(negative_feedback, -1))
        ranking = []
        for comments, student in zip(report, student_id):
            score = sum(points.get(word, 0) for word in comments.split())
            ranking.append((-score, student))
        ranking.sort()
        return [student for _, student in ranking[:k]]
