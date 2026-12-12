# Used Car Database: CRUD Application

A web-based application developed using **Python**, **Streamlit**, and **MySQL** to manage and analyze a used car listings dataset.

The project uses **9,582 car listings** from a CSV dataset, transforms the raw data into a normalized relational database, and provides an interactive interface for managing records and performing analytical queries.

---

## Features

- **Create:** Add new car listings by selecting brand, model, fuel type, transmission, and ownership type.
- **Read & Filter:** View and filter cars by brand, model, fuel type, transmission, ownership type, year, mileage, and price.
- **Update:** Find a car by its ID and update its year, mileage, price, and posting date.
- **Delete:** Remove car listings using their IDs.
- **Query:** Run predefined analytical queries, including average prices by brand/model, car counts by fuel type, and lists of the 10 most expensive or lowest-mileage cars.

---

## Project Structure

```text
VY Proje/
├── main.py
├── used_car.csv
└── SQL/
    ├── schema.sql
    └── insert_data.sql
```

---

## Database Design

The raw dataset is organized into normalized relational tables to reduce data repetition.

- **Staging Table:** `raw_used_cars`, which holds the imported CSV data before it is distributed into the normalized tables below. It is created manually during the import step and is not part of `schema.sql`.
- **Lookup Tables:** `brands`, `models`, `fuel_types`, `transmission`, `ownership_types`
- **Main Table:** `cars`, which references the lookup tables using foreign keys.
- **View:** `car_details`, which joins the tables and provides a readable dataset for the Read and Query sections.

---

## How to Run

1. Install the required packages:

   ```bash
   pip install streamlit mysql-connector-python
   ```

2. Create the database in MySQL:

   ```sql
   CREATE DATABASE used_car_project;
   USE used_car_project;
   ```

3. Execute `SQL/schema.sql` to create the tables and view.

4. Import `used_car.csv` into a staging table named `raw_used_cars`. You can use MySQL Workbench's Table Data Import Wizard with `;` as the delimiter.

   Required column names:

   `brand_name`, `model_name`, `year`, `km_driven`, `transmission_name`, `ownership_type`, `fuel_type_name`, `price`, `car_id`, `posted_date`

5. Execute `SQL/insert_data.sql` to populate the normalized tables.

6. Update the MySQL connection settings (`user` and `password`) in `main.py`.

7. Run the application:

   ```bash
   streamlit run main.py
   ```

---

## Technologies Used

- Python
- Streamlit
- MySQL
- mysql-connector-python

---

## Notes

- This project was developed as part of a university course.
- The application interface is in English, while predefined query names are in Turkish.
- New records are assigned the next available ID using `MAX(car_id) + 1`.