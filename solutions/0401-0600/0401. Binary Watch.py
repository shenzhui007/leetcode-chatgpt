from typing import List

class Solution:
    def readBinaryWatch(self, turnedOn: int) -> List[str]:
        times = []
        
        # Generate all possible combinations of turnedOn LEDs
        for i in range(12):
            for j in range(60):
                if bin(i).count('1') + bin(j).count('1') == turnedOn:
                    times.append(f"{i}:{j:02d}")
        
        return times
