from typing import List

class Solution:
    def removeComments(self, source: List[str]) -> List[str]:
        in_block_comment = False
        result = []
        
        for line in source:
            i = 0
            
            if not in_block_comment:
                new_line = []
                
            while i < len(line):
                if line[i:i+2] == '/*' and not in_block_comment:
                    in_block_comment = True
                    i += 1
                elif line[i:i+2] == '*/' and in_block_comment:
                    in_block_comment = False
                    i += 1
                elif line[i:i+2] == '//' and not in_block_comment:
                    break
                elif not in_block_comment:
                    new_line.append(line[i])
                
                i += 1
            
            if new_line and not in_block_comment:
                result.append(''.join(new_line))
        
        return result
