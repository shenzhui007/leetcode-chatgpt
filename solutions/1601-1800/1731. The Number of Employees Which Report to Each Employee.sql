SELECT m.employee_id,m.name,COUNT(*) reports_count,ROUND(AVG(e.age)) average_age FROM Employees m JOIN Employees e ON e.reports_to=m.employee_id GROUP BY m.employee_id,m.name ORDER BY m.employee_id;
