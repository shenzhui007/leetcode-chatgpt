SELECT DISTINCT p.product_id,COALESCE((SELECT new_price FROM Products q WHERE q.product_id=p.product_id AND change_date<='2019-08-16' ORDER BY change_date DESC LIMIT 1),10) price FROM Products p;
