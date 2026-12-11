from typing import Optional

class Solution:
    def isSubPath(self, head: Optional[ListNode], root: Optional[TreeNode]) -> bool:
        pat=[]
        while head:
            pat.append(head.val)
            head=head.next
        lps=[0]*len(pat)
        j=0
        for i in range(1,len(pat)):
            while j and pat[i]!=pat[j]:
                j=lps[j-1]
            if pat[i]==pat[j]:
                j+=1
            lps[i]=j
        stack=[(root,0)]
        while stack:
            node,j=stack.pop()
            if not node:
                continue
            while j and node.val!=pat[j]:
                j=lps[j-1]
            if node.val==pat[j]:
                j+=1
            if j==len(pat):
                return True
            stack.extend(((node.left,j),(node.right,j)))
        return False
