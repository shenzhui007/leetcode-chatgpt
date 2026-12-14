from typing import List


class Solution:
    def smallestSufficientTeam(self, req_skills: List[str], people: List[List[str]]) -> List[int]:
        skills = {skill:i for i,skill in enumerate(req_skills)}
        dp = {0:0}
        for i,person in enumerate(people):
            mask = sum(1 << skills[skill] for skill in set(person) if skill in skills)
            if not mask:
                continue
            for covered,team in list(dp.items()):
                updated = covered | mask
                if updated == covered:
                    continue
                if updated not in dp or dp[updated].bit_count() > team.bit_count()+1:
                    dp[updated] = team | (1 << i)
        answer = dp[(1<<len(skills))-1]
        return [i for i in range(len(people)) if answer>>i&1]
