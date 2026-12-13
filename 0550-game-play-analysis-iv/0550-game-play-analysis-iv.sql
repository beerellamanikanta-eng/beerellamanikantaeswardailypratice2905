/* Write your T-SQL query statement below */
WITH cte AS (
    SELECT
        player_id,
        MIN(event_date) AS first_login
    FROM Activity
    GROUP BY player_id
)

SELECT
    ROUND(
        COUNT(a.player_id) * 1.0 / (SELECT COUNT(*) FROM cte),
        2
    ) AS fraction
FROM cte c
JOIN Activity a
    ON c.player_id = a.player_id
    AND a.event_date = DATEADD(DAY, 1, c.first_login);