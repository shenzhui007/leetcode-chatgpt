SELECT name FROM SalesPerson s WHERE NOT EXISTS (SELECT 1 FROM Orders o JOIN Company c USING(com_id) WHERE c.name='RED' AND o.sales_id=s.sales_id);
