SELECT name,SUM(amount) balance FROM Users JOIN Transactions USING(account) GROUP BY account,name HAVING SUM(amount)>10000;
