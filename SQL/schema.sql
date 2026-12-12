CREATE TABLE brands (
brand_id INT AUTO_INCREMENT PRIMARY KEY,
brand_name VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE fuel_types (
fuel_type_id INT AUTO_INCREMENT PRIMARY KEY,
fuel_type_name VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE transmission (
transmission_id INT AUTO_INCREMENT PRIMARY KEY,
transmission_name VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE ownership_types (
ownership_id INT AUTO_INCREMENT PRIMARY KEY,
ownership_type VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE models (
model_id INT AUTO_INCREMENT PRIMARY KEY,
model_name VARCHAR(100) NOT NULL,
brand_id INT NOT NULL,
FOREIGN KEY (brand_id) REFERENCES brands(brand_id)
);

CREATE TABLE cars (
car_id INT PRIMARY KEY,
model_id INT NOT NULL,
year INT,
km_driven INT,
transmission_id INT,
ownership_id INT,
fuel_type_id INT,
posted_date DATE,
price INT,
FOREIGN KEY (model_id) REFERENCES models(model_id),
FOREIGN KEY (transmission_id) REFERENCES transmission(transmission_id),
FOREIGN KEY (ownership_id) REFERENCES ownership_types(ownership_id),
FOREIGN KEY (fuel_type_id) REFERENCES fuel_types(fuel_type_id)
);

CREATE VIEW car_details AS
SELECT
c.car_id,
b.brand_name,
m.model_name,
c.year,
c.km_driven,
f.fuel_type_name,
t.transmission_name,
o.ownership_type,
c.posted_date,
c.price
FROM cars c
JOIN models m
ON c.model_id = m.model_id
JOIN brands b
ON m.brand_id = b.brand_id
JOIN fuel_types f
ON c.fuel_type_id = f.fuel_type_id
JOIN transmission t
ON c.transmission_id = t.transmission_id
JOIN ownership_types o
ON c.ownership_id = o.ownership_id;