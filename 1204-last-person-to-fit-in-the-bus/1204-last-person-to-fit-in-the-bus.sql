/* Write your T-SQL query statement below */
WITH CTE AS
(
    SELECT
        person_name,
        SUM(weight) OVER(ORDER BY turn) AS total_weight
    FROM Queue
)
SELECT TOP 1
    person_name
FROM CTE
WHERE total_weight <= 1000
ORDER BY total_weight DESC;