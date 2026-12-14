from typing import List

class Solution:
    def maxNumOfSubstrings(self, s: str) -> List[str]:
        first, last = {}, {}
        for i, char in enumerate(s):
            first.setdefault(char, i)
            last[char] = i

        intervals = []
        for char, start in first.items():
            end = last[char]
            cursor = start
            while cursor <= end:
                inside = s[cursor]
                if first[inside] < start:
                    break
                end = max(end, last[inside])
                cursor += 1
            if cursor > end:
                intervals.append((end, start))

        result = []
        previous_end = -1
        for end, start in sorted(intervals, key=lambda interval: (interval[0], -interval[1])):
            if start > previous_end:
                result.append(s[start:end + 1])
                previous_end = end
        return result
