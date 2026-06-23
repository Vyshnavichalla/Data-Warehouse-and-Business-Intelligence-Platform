SELECT
    c."Country",
    SUM(f."Total Revenue") AS total_revenue
FROM fact_sales f
JOIN dim_country c
ON f."Country_ID" = c."Country_ID"
GROUP BY c."Country"
ORDER BY total_revenue DESC
LIMIT 10;


SELECT
    p."Item Type",
    SUM(f."Total Profit") AS total_profit
FROM fact_sales f
JOIN dim_product p
ON f."Product_ID" = p."Product_ID"
GROUP BY p."Item Type"
ORDER BY total_profit DESC;


-