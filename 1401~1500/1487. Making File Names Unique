from typing import List

class Solution:
    def getFolderNames(self, names: List[str]) -> List[str]:
        next_suffix = {}
        result = []
        for name in names:
            chosen = name
            if name in next_suffix:
                suffix = next_suffix[name]
                chosen = f'{name}({suffix})'
                while chosen in next_suffix:
                    suffix += 1
                    chosen = f'{name}({suffix})'
                next_suffix[name] = suffix + 1
            next_suffix[chosen] = 1
            result.append(chosen)
        return result
