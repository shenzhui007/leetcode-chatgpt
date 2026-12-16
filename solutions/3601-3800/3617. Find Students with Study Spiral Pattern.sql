WITH s AS (
 SELECT *,ROW_NUMBER() OVER w rn,DATEDIFF(session_date,LAG(session_date) OVER w) gap_days
 FROM study_sessions WINDOW w AS (PARTITION BY student_id ORDER BY session_date,session_id)
), c AS (
 SELECT student_id,COUNT(DISTINCT subject) cycle_length,SUM(hours_studied) total_study_hours
 FROM s GROUP BY student_id HAVING cycle_length>=3 AND COUNT(*)>=2*cycle_length AND MAX(gap_days)<=2
)
SELECT student_id,student_name,major,cycle_length,total_study_hours FROM c JOIN students USING(student_id)
WHERE NOT EXISTS (SELECT 1 FROM s a JOIN s b ON a.student_id=b.student_id WHERE b.rn=a.rn+c.cycle_length AND a.student_id=c.student_id AND a.subject<>b.subject)
ORDER BY cycle_length DESC,total_study_hours DESC;
