SELECT name,COALESCE(SUM(distance),0) travelled_distance FROM Users u LEFT JOIN Rides r ON u.id=r.user_id GROUP BY u.id,name ORDER BY travelled_distance DESC,name;
