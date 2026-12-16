WITH totals AS (
 SELECT ELT(1+FLOOR(MOD(MONTH(sale_date),12)/3),'Winter','Spring','Summer','Fall') season,category,SUM(quantity) total_quantity,SUM(quantity*price) total_revenue
 FROM sales JOIN products USING(product_id) GROUP BY season,category
), ranked AS (SELECT *,ROW_NUMBER() OVER(PARTITION BY season ORDER BY total_quantity DESC,total_revenue DESC,category) rn FROM totals)
SELECT season,category,total_quantity,total_revenue FROM ranked WHERE rn=1 ORDER BY season;
