SELECT * FROM products WHERE REGEXP_LIKE(description,'(^|[^[:alnum:]_])SN[0-9]{4}-[0-9]{4}([^[:alnum:]_]|$)','c') ORDER BY product_id;
