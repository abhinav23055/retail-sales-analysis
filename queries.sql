-- All sales and returns together
CREATE OR REPLACE VIEW transactions AS
SELECT * FROM sales UNION ALL SELECT * FROM returns;

-- Top 10 products by net revenue
SELECT stockcode, MAX(description) AS product,
       ROUND(SUM(revenue)::numeric, 2) AS net_revenue
FROM transactions GROUP BY stockcode ORDER BY net_revenue DESC LIMIT 10;

-- Country share (window function)
SELECT country, ROUND(SUM(revenue)::numeric, 2) AS net_revenue,
       ROUND((100 * SUM(revenue) / SUM(SUM(revenue)) OVER ())::numeric, 1) AS share_pct
FROM transactions GROUP BY country ORDER BY net_revenue DESC LIMIT 10;

-- Monthly trend
SELECT TO_CHAR(invoicedate, 'YYYY-MM') AS month,
       ROUND(SUM(revenue)::numeric, 2) AS net_revenue
FROM transactions GROUP BY 1 ORDER BY 1;

-- Very large cancelled orders
SELECT invoice, stockcode, quantity, revenue, invoicedate
FROM transactions WHERE ABS(quantity) > 70000 ORDER BY invoicedate;