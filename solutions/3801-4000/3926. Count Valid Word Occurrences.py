from typing import List


class Solution:
    def countWordOccurrences(self, chunks: List[str], queries: List[str]) -> List[int]:
        import re
        from collections import Counter
        words = Counter(re.findall("[a-z]+(?:-[a-z]+)*", "".join(chunks)))
        return [words[q] for q in queries]
