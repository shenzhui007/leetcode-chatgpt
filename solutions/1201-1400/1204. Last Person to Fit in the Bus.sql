WITH q AS (SELECT person_name,turn,SUM(weight) OVER(ORDER BY turn) total FROM Queue) SELECT person_name FROM q WHERE total<=1000 ORDER BY turn DESC LIMIT 1;
