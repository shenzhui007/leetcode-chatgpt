WITH RECURSIVE chars AS (
 SELECT content_id,content_text,1 AS i,1 AS start_i FROM user_content
 UNION ALL
 SELECT content_id,content_text,i+1,IF(SUBSTRING(content_text,i,1)=' ',i+1,start_i) FROM chars WHERE i<CHAR_LENGTH(content_text)
), parts AS (
 SELECT *,SUBSTRING(content_text,i,1) ch,SUBSTRING_INDEX(SUBSTRING(content_text,start_i),' ',1) word_text FROM chars
)
SELECT content_id,content_text original_text,GROUP_CONCAT(CASE
 WHEN word_text NOT REGEXP '^[a-zA-Z]' THEN ch
 WHEN i=start_i OR (SUBSTRING(content_text,i-1,1)='-' AND word_text REGEXP '^[a-zA-Z]+(-[a-zA-Z]+)+$') THEN UPPER(ch)
 ELSE LOWER(ch) END ORDER BY i SEPARATOR '') converted_text
FROM parts GROUP BY content_id,content_text;
