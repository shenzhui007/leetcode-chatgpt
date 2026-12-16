WITH days AS (SELECT user_id,action_date,MIN(action) action FROM activity GROUP BY user_id,action_date HAVING COUNT(*)=1),
groups_by_day AS (SELECT *,TO_DAYS(action_date)-ROW_NUMBER() OVER(PARTITION BY user_id,action ORDER BY action_date) grp FROM days),
streaks AS (SELECT user_id,action,COUNT(*) streak_length,MIN(action_date) start_date,MAX(action_date) end_date FROM groups_by_day GROUP BY user_id,action,grp HAVING COUNT(*)>=5),
r AS (SELECT *,ROW_NUMBER() OVER(PARTITION BY user_id ORDER BY streak_length DESC,action,start_date DESC) rn FROM streaks)
SELECT user_id,action,streak_length,start_date,end_date FROM r WHERE rn=1 ORDER BY streak_length DESC,user_id;
