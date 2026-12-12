INSERT INTO brands (brand_name)
SELECT DISTINCT TRIM(brand_name)
FROM raw_used_cars
WHERE brand_name IS NOT NULL
AND TRIM(brand_name) <> '';

INSERT INTO fuel_types (fuel_type_name)
SELECT DISTINCT TRIM(fuel_type_name)
FROM raw_used_cars
WHERE fuel_type_name IS NOT NULL
AND TRIM(fuel_type_name) <> '';

INSERT INTO transmission (transmission_name)
SELECT DISTINCT TRIM(transmission_name)
FROM raw_used_cars
WHERE transmission_name IS NOT NULL
AND TRIM(transmission_name) <> '';

INSERT INTO ownership_types (ownership_type)
SELECT DISTINCT TRIM(ownership_type)
FROM raw_used_cars
WHERE ownership_type IS NOT NULL
AND TRIM(ownership_type) <> '';

INSERT INTO models (model_name, brand_id)
SELECT DISTINCT
TRIM(r.model_name),
b.brand_id
FROM raw_used_cars r
JOIN brands b
ON TRIM(r.brand_name) = b.brand_name
WHERE r.model_name IS NOT NULL
AND TRIM(r.model_name) <> '';

INSERT INTO cars (
car_id,
model_id,
year,
km_driven,
transmission_id,
ownership_id,
fuel_type_id,
posted_date,
price
)
SELECT
CAST(NULLIF(TRIM(r.car_id), '') AS UNSIGNED),
m.model_id,
CAST(NULLIF(TRIM(r.year), '') AS UNSIGNED),
CAST(NULLIF(TRIM(r.km_driven), '') AS UNSIGNED),
t.transmission_id,
o.ownership_id,
f.fuel_type_id,
STR_TO_DATE(NULLIF(TRIM(r.posted_date), ''), '%Y-%m-%d'),
CAST(NULLIF(TRIM(r.price), '') AS UNSIGNED)
FROM raw_used_cars r
JOIN brands b
ON TRIM(r.brand_name) = b.brand_name
JOIN models m
ON TRIM(r.model_name) = m.model_name
AND b.brand_id = m.brand_id
JOIN transmission t
ON TRIM(r.transmission_name) = t.transmission_name
JOIN ownership_types o
ON TRIM(r.ownership_type) = o.ownership_type
JOIN fuel_types f
ON TRIM(r.fuel_type_name) = f.fuel_type_name
WHERE TRIM(r.car_id) <> '';