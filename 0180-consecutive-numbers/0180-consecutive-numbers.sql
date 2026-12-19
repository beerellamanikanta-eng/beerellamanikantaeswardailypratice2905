/* Write your T-SQL query statement below */
SELECT distinct  L1.num as ConsecutiveNums
FROM Logs L1
JOIN Logs L2
    ON L1.id = L2.id-1
JOIN Logs L3
    ON L2.id =L3.id-1
AND 
L1.num=L2.num
AND 
L2.num=L3.num