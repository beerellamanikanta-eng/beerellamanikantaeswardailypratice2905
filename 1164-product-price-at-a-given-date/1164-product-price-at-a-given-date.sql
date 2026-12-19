WITH CTE AS
(
    SELECT
        product_id,
        new_price,
        ROW_NUMBER() OVER
        (
            PARTITION BY product_id
            ORDER BY change_date DESC
        ) AS rn
    FROM Products
    WHERE change_date <= '2019-08-16'
)
SELECT
    DISTINCT P.product_id,
    ISNULL(C.new_price, 10) AS price
FROM Products AS P
LEFT JOIN CTE C
    ON P.product_id = C.product_id
    AND C.rn = 1;