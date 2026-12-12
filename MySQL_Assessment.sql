CREATE DATABASE product_assessment;

USE product_assessment;

CREATE TABLE products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(50),
    price DECIMAL(10,2),
    quantity INT,
    category_id INT
);

INSERT INTO products
(product_id, product_name, price, quantity, category_id)
VALUES
(1, 'Laptop', 50000, 10, 1),
(2, 'Mouse', 500, 50, 1),
(3, 'Keyboard', 1200, 30, 1),
(4, 'Office Chair', 6000, 15, 2),
(5, 'Study Table', 8000, 8, 2),
(6, 'Notebook', 100, 100, 3),
(7, 'Pen', 20, 200, 3),
(8, 'Headphones', 2500, 20, 1),
(9, 'Water Bottle', 300, 40, 4),
(10, 'Smartwatch', 7000, 12, 5);


-- Second Table for Joins
CREATE TABLE categories (
    category_id INT PRIMARY KEY,
    category_name VARCHAR(50)
);

INSERT INTO categories
(category_id, category_name)
VALUES
(1, 'Electronics'),
(2, 'Furniture'),
(3, 'Stationery'),
(4, 'Accessories'),
(5, 'Wearables'),
(6, 'Books');

select * from products;

 -- question 1.

select product_name,quantity,price
from products
where product_name like '%o%'
and quantity > 10
order by price  desc limit 5 ;

-- question 2

select count(product_name),
 avg(price) as average,
 max(price) as highest,
 min(price) as lowest, 
 ROUND(AVG(price), 2) AS rounded_average_deciaml_two
from products;


-- question 3

SELECT category_id, COUNT(product_id) AS total_products
FROM products
GROUP BY category_id
HAVING COUNT(product_id) >= 2;


-- question 4

select products.product_name, products.price, categories.category_name
from products
inner join categories on products.category_id = categories.category_id;

-- question 5
SELECT 
    categories.category_id, 
    categories.category_name, 
    COUNT(products.product_id) AS total_products
FROM categories 
left JOIN products  ON categories.category_id = products.category_id
GROUP BY categories.category_id, categories.category_name;


-- question 6
select product_name,price as average_price
from products
where price > (select avg(price) as average
from products);

-- question 7

select product_name as expensive_product,price as highest_price
from products
where price = (select max(price) as highest from products);

-- question 8

SELECT 
    categories.category_name, 
    COUNT(products.product_id) AS total_products, 
    ROUND(AVG(products.price),2) AS average_price
FROM categories 
left JOIN products  ON categories.category_id = products.category_id
GROUP BY categories.category_id, categories.category_name
ORDER BY average_price DESC;






