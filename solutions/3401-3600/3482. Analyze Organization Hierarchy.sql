WITH RECURSIVE paths AS (
 SELECT employee_id ancestor,employee_id child,salary FROM Employees
 UNION ALL SELECT p.ancestor,e.employee_id,e.salary FROM paths p JOIN Employees e ON e.manager_id=p.child
), levels AS (SELECT child,COUNT(*) lvl FROM paths GROUP BY child)
SELECT e.employee_id,e.employee_name,l.lvl AS level,COUNT(*)-1 team_size,SUM(p.salary) budget
FROM Employees e JOIN paths p ON e.employee_id=p.ancestor JOIN levels l ON l.child=e.employee_id
GROUP BY e.employee_id,e.employee_name,l.lvl ORDER BY level,budget DESC,employee_name;
