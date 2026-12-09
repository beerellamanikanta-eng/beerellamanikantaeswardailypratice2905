/* Write your T-SQL query statement below */
select u.unique_id , e.name from Employees as e left join EmployeeUNI  as u
ON e.id = u.id