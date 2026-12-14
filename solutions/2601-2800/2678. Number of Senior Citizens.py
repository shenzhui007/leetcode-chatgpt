from typing import List


class Solution:
    def countSeniors(self, details: List[str]) -> int:
        return sum(int(record[11:13]) > 60 for record in details)
