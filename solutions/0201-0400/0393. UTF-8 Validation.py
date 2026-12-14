from typing import List

class Solution:
    def validUtf8(self, data: List[int]) -> bool:
        num_bytes = 0
        
        for num in data:
            # Check if the current number is a valid start of a new character
            if num_bytes == 0:
                if (num >> 5) == 0b110:
                    num_bytes = 1
                elif (num >> 4) == 0b1110:
                    num_bytes = 2
                elif (num >> 3) == 0b11110:
                    num_bytes = 3
                elif (num >> 7) != 0:
                    return False
            else:
                # Check if the current number is a continuation byte
                if (num >> 6) != 0b10:
                    return False
                num_bytes -= 1
        
        # Check if there are any incomplete characters
        return num_bytes == 0
