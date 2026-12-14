from typing import List


class Solution:
    def reorderLogFiles(self, logs: List[str]) -> List[str]:
        def key(log):
            identifier, body = log.split(" ", 1)
            if body[0].isdigit():
                return (1,)
            return (0, body, identifier)

        return sorted(logs, key=key)
