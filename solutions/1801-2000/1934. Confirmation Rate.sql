SELECT s.user_id,ROUND(IFNULL(AVG(c.action='confirmed'),0),2) confirmation_rate FROM Signups s LEFT JOIN Confirmations c USING(user_id) GROUP BY s.user_id;
