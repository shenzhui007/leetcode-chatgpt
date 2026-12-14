import re
from collections import Counter
from typing import List


class Solution:
    def mostCommonWord(self, paragraph: str, banned: List[str]) -> str:
        excluded = set(banned)
        counts = Counter(
            word for word in re.findall(r"[a-z]+", paragraph.lower())
            if word not in excluded
        )
        return counts.most_common(1)[0][0]
