class Solution:
    def strongPasswordChecker(self, password: str) -> int:
        n=len(password)
        missing=3-sum((any(c.islower() for c in password),
                       any(c.isupper() for c in password),
                       any(c.isdigit() for c in password)))
        runs=[]
        i=0
        while i<n:
            j=i+1
            while j<n and password[j]==password[i]:
                j+=1
            if j-i>=3:
                runs.append(j-i)
            i=j
        replacements=sum(length//3 for length in runs)
        if n<6:
            return max(6-n,missing)
        if n<=20:
            return max(replacements,missing)
        deletions=n-20
        remaining=deletions
        for remainder in (0,1):
            cost=remainder+1
            groups=sum(length%3==remainder for length in runs)
            reduced=min(groups,remaining//cost)
            replacements-=reduced
            remaining-=reduced*cost
        replacements=max(0,replacements-remaining//3)
        return deletions+max(missing,replacements)
