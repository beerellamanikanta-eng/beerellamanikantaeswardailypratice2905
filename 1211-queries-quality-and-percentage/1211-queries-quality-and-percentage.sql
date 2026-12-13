SELECT
    query_name,
    cast(AVG(rating*1.0 / position) as decimal(10,2)) AS quality,
    ROUND(
        SUM(CASE WHEN rating < 3 THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS poor_query_percentage
FROM Queries
GROUP BY query_name
ORDER BY query_name desc