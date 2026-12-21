-- MySQL 8. Import orders.csv with Workbench's Table Data Import Wizard into this table.
CREATE DATABASE IF NOT EXISTS delivery_db;
USE delivery_db;
CREATE TABLE orders (
  order_id INT PRIMARY KEY, order_date DATE, warehouse VARCHAR(20), courier VARCHAR(20),
  order_value_usd INT, promised_days INT, dispatch_days INT, transit_days INT,
  delivery_days INT, is_late TINYINT);

-- 1. How big is the problem?
SELECT COUNT(*) orders, SUM(is_late) late, ROUND(AVG(is_late)*100,2) late_pct FROM orders;

-- 2. Which courier is slow?
SELECT courier, COUNT(*) orders, ROUND(AVG(transit_days),2) avg_transit,
       ROUND(AVG(is_late)*100,2) late_pct
FROM orders GROUP BY courier ORDER BY late_pct DESC;

-- 3. Which warehouse dispatches slowly, and when?
SELECT warehouse, QUARTER(order_date) qtr, ROUND(AVG(dispatch_days),2) avg_dispatch,
       ROUND(AVG(is_late)*100,2) late_pct
FROM orders GROUP BY warehouse, QUARTER(order_date) ORDER BY late_pct DESC;

-- 4. Rank courier and warehouse pairs
SELECT warehouse, courier, SUM(is_late) late_orders,
       RANK() OVER (ORDER BY SUM(is_late) DESC) rnk
FROM orders GROUP BY warehouse, courier;
