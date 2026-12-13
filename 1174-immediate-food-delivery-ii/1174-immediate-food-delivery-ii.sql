
WITH cte AS (
    SELECT *,
           DENSE_RANK() OVER (
               PARTITION BY customer_id
               ORDER BY order_date
           ) AS rnk
    FROM Delivery
)

SELECT
    ROUND(
        AVG(
            CASE
                WHEN order_date = customer_pref_delivery_date
                THEN 1.0
                ELSE 0
            END
        ) * 100,
        2
    ) AS immediate_percentage
FROM cte
WHERE rnk = 1;
