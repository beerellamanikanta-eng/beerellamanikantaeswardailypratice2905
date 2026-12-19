SELECT
    P.product_id,
    ISNULL(LP.new_price, 10) AS price
FROM
(
    SELECT DISTINCT product_id
    FROM Products
) P
LEFT JOIN Products LP
    ON P.product_id = LP.product_id
    AND LP.change_date = 
    (
        SELECT MAX(change_date)
        FROM Products P2
        WHERE P2.product_id = P.product_id
          AND P2.change_date <= '2019-08-16'
    );