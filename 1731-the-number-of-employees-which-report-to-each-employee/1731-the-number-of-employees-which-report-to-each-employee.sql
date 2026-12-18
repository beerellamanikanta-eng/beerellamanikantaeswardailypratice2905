SELECT 
    s.employee_id,
    s.name,
    COUNT(e.employee_id) AS reports_count,
    ROUND(AVG(e.age * 1.0), 0) AS average_age
FROM Employees AS s
JOIN Employees AS e
    ON s.employee_id = e.reports_to
GROUP BY
    s.employee_id,
    s.name
ORDER BY
    s.employee_id;