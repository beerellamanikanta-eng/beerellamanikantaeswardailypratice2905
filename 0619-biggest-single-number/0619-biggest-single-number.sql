/* Write your T-SQL query statement below */
select max(num) as num from (
select num
from  MyNumbers
GROUP BY num
having  count(num)=1) as T