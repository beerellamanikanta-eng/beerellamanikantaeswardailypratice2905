/* Write your T-SQL query statement below */
SELECT 
      user_id , COUNT(follower_id)  as followers_count
From Followers
group by user_id