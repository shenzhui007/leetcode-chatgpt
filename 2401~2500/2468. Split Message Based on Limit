from typing import List

class Solution:
    def splitMessage(self, message: str, limit: int) -> List[str]:
        index_digits = 0
        for count in range(1, len(message) + 1):
            width = len(str(count))
            last_capacity = limit - 3 - 2 * width
            if last_capacity <= 0:
                return []
            index_digits += width
            capacity = count * (limit - 3 - width) - index_digits
            if capacity - last_capacity < len(message) <= capacity:
                result = []
                start = 0
                for index in range(1, count + 1):
                    suffix = f'<{index}/{count}>'
                    end = start + limit - len(suffix)
                    result.append(message[start:end] + suffix)
                    start = end
                return result
        return []
