SELECT * FROM medicines;

SELECT name, category, price
FROM medicines;

SELECT * FROM medicines
WHERE stock_quantity < 50;

SELECT * FROM medicines
ORDER BY price DESC;

SELECT * FROM medicines
WHERE category = 'Antibiotic';

SELECT name AS medicine_name,
supplier_name
FROM medicines
JOIN suppliers
ON medicines.supplier_id = suppliers.supplier_id;

SELECT order_id,
name AS medicine_name,
quantity,
order_date
FROM orders
JOIN medicines
ON orders.medicine_id = medicines.medicine_id;

SELECT name AS medicine_name,
alert_type,
status
FROM medicines
JOIN alerts
ON medicines.medicine_id = alerts.medicine_id;

SELECT COUNT(*) AS Total_number_of_medicines
FROM medicines;

SELECT ROUND(AVG(price),2) AS Average_price
FROM medicines;

SELECT SUM(stock_quantity) AS Total_stock
FROM medicines;

SELECT supplier_name,
SUM(quantity) AS Total_order_quantity
FROM orders
JOIN suppliers
ON orders.supplier_id = suppliers.supplier_id
GROUP BY supplier_name;

CREATE VIEW low_stock_view AS
SELECT medicine_id,
name AS medicine_name,
stock_quantity
FROM medicines
WHERE stock_quantity < 50;

SELECT * FROM low_stock_view;