import mysql.connector
import streamlit as st

mydb = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="your_password",
    database="used_car_project"
)
mycursor=mydb.cursor()


def main():
    st.title("CRUD OPERATION WITH MYSQL")
    option = st.sidebar.selectbox("Operations",("Select Operation","Create","Read/Filter","Update","Delete","Query"))
    
    if option == "Select Operation":
        pass
    
    elif option == "Create":
        st.subheader("Create New Record")

        mycursor.execute("""
            SELECT m.model_id, b.brand_name, m.model_name
            FROM models m
            JOIN brands b ON m.brand_id = b.brand_id
            ORDER BY b.brand_name, m.model_name
        """)
        models = mycursor.fetchall()
        
        model_options = {
            f"{row[1]} - {row[2]}": row[0]
            for row in models
        }

        selected_model_text = st.selectbox(
            "Brand - Model",
            list(model_options.keys())
        )
        model_id = model_options[selected_model_text]
        

        mycursor.execute("""
            SELECT fuel_type_id, fuel_type_name
            FROM fuel_types
            ORDER BY fuel_type_name
        """)
        fuels = mycursor.fetchall()

        fuel_options = {
            row[1]: row[0]
            for row in fuels
        }

        selected_fuel_text = st.selectbox(
            "Select Fuel Type",
            list(fuel_options.keys())
        )
        fuel_type_id = fuel_options[selected_fuel_text]
        
 
        mycursor.execute("""
            SELECT transmission_id, transmission_name
            FROM transmission
            ORDER BY transmission_name
        """)
        transmissions = mycursor.fetchall()

        transmission_options = {
            row[1]: row[0]
            for row in transmissions
        }

        selected_transmission_text = st.selectbox(
            "Select Transmission",
            list(transmission_options.keys())
        )
        transmission_id = transmission_options[selected_transmission_text]
        

        mycursor.execute("""
            SELECT ownership_id, ownership_type
            FROM ownership_types
            ORDER BY ownership_type
        """)
        ownerships = mycursor.fetchall()

        ownership_options = {
            row[1]: row[0]
            for row in ownerships
        }

        selected_ownership_text = st.selectbox(
            "Select Ownership Type",
            list(ownership_options.keys())
        )
        ownership_id = ownership_options[selected_ownership_text]
        

        year = st.number_input("Year", min_value=0, max_value=2100)
        km_driven = st.number_input("KM Driven", min_value=0)
        posted_date = st.date_input("Posted Date")
        price = st.number_input("Price", min_value=0)
        
        
        if st.button("Create"):
            mycursor.execute("SELECT MAX(car_id) FROM cars")
            max_id = mycursor.fetchone()[0]
            new_car_id =  max_id + 1
            
            sql = """INSERT INTO cars(
                    car_id,
                    model_id,
                    year,
                    km_driven,
                    transmission_id,
                    ownership_id,
                    fuel_type_id,
                    posted_date,
                    price
                )VALUES (%s,%s, %s, %s, %s, %s, %s, %s, %s)
            """

            val = (
                new_car_id,
                model_id,
                year,
                km_driven,
                transmission_id,
                ownership_id,
                fuel_type_id,
                posted_date,
                price
            )
            
            mycursor.execute(sql, val)
            mydb.commit()

            st.success("Record Created Successfully!")
        
        
    elif option == "Read/Filter":
        st.subheader("Read Records")

        query = "SELECT * FROM car_details WHERE 1=1"
        values = []

        # Brand
        mycursor.execute("SELECT DISTINCT brand_name FROM car_details ORDER BY brand_name")
        brands = ["All"] + [row[0] for row in mycursor.fetchall()]
        selected_brand = st.selectbox("Select Brand", brands)

        # Model
        if selected_brand != "All":
            mycursor.execute(
                "SELECT DISTINCT model_name FROM car_details WHERE brand_name = %s ORDER BY model_name",
                (selected_brand,)
            )
        else:
            mycursor.execute("SELECT DISTINCT model_name FROM car_details ORDER BY model_name")

        models = ["All"] + [row[0] for row in mycursor.fetchall()]
        selected_model = st.selectbox("Select Model", models)

        # Fuel
        mycursor.execute("SELECT DISTINCT fuel_type_name FROM car_details ORDER BY fuel_type_name")
        fuels = ["All"] + [row[0] for row in mycursor.fetchall()]
        selected_fuel = st.selectbox("Select Fuel Type", fuels)

        # Transmission
        mycursor.execute("SELECT DISTINCT transmission_name FROM car_details ORDER BY transmission_name")
        transmissions = ["All"] + [row[0] for row in mycursor.fetchall()]
        selected_transmission = st.selectbox("Select Transmission", transmissions)

        # Ownership
        mycursor.execute("SELECT DISTINCT ownership_type FROM car_details ORDER BY ownership_type")
        ownerships = ["All"] + [row[0] for row in mycursor.fetchall()]
        selected_ownership = st.selectbox("Select Ownership Type", ownerships)

        text_filters = {
            "brand_name": selected_brand,
            "model_name": selected_model,
            "fuel_type_name": selected_fuel,
            "transmission_name": selected_transmission,
            "ownership_type": selected_ownership
        }

        for column, value in text_filters.items():
            if value != "All":
                query += f" AND {column} = %s"
                values.append(value)

 
        mycursor.execute("SELECT MIN(year), MAX(year) FROM car_details")
        min_year, max_year = mycursor.fetchone()
        min_year = st.number_input("Minimum Year", value=int(min_year))
        max_year = st.number_input("Maximum Year", value=int(max_year))

        mycursor.execute("SELECT MIN(km_driven), MAX(km_driven) FROM car_details")
        min_km, max_km = mycursor.fetchone()
        min_km = st.number_input("Minimum KM", value=int(min_km))
        max_km = st.number_input("Maximum KM", value=int(max_km))

        mycursor.execute("SELECT MIN(price), MAX(price) FROM car_details")
        min_price, max_price = mycursor.fetchone()
        min_price = st.number_input("Minimum Price", value=int(min_price))
        max_price = st.number_input("Maximum Price", value=int(max_price))

        range_filters = {
            "year": (min_year, max_year),
            "km_driven": (min_km, max_km),
            "price": (min_price, max_price)
        }

        for column, (min_val, max_val) in range_filters.items():
            query += f" AND {column} BETWEEN %s AND %s"
            values.extend([min_val, max_val])

        query += " ORDER BY car_id ASC"

        mycursor.execute(query, tuple(values))
        result = mycursor.fetchall()

        columns = [desc[0] for desc in mycursor.description]
        data = [dict(zip(columns, row)) for row in result]

        st.dataframe(data, width="stretch")   
        
    
    elif option == "Update":
        st.subheader("Update a Record")

        car_id = st.number_input("Enter Car ID", min_value=1)
        
        if st.button("Get Record"):
            mycursor.execute("""
                SELECT year, km_driven, price, posted_date
                FROM cars
                WHERE car_id = %s
            """, (car_id,))

            record = mycursor.fetchone()

            if record:
                st.session_state["update_car_id"] = car_id
                st.session_state["update_record"] = record
            else:
                st.error("Record not found!")

        if "update_record" in st.session_state:
            year, km_driven, price, posted_date = st.session_state["update_record"]

            new_year = st.number_input("Year", value=int(year))
            new_km = st.number_input("KM Driven", value=int(km_driven))
            new_price = st.number_input("Price", value=int(price))
            new_posted_date = st.date_input("Posted Date", value=posted_date)

            if st.button("Update"):
                sql = """
                    UPDATE cars
                    SET year = %s,
                        km_driven = %s,
                        price = %s,
                        posted_date = %s
                    WHERE car_id = %s
                """

                val = (
                    new_year,
                    new_km,
                    new_price,
                    new_posted_date,
                    st.session_state["update_car_id"]
                )

                mycursor.execute(sql, val)
                mydb.commit()

                st.success("Record Updated Successfully!")
                
                st.session_state.pop("update_record", None)
                st.session_state.pop("update_car_id", None)

    
    elif option == "Delete":
        st.subheader("Delete a Record")
        car_id = st.number_input("Enter Car ID", min_value=1)
        if st.button("Delete"):
            sql = "delete from cars where car_id =%s"
            val = (car_id,)
            mycursor.execute(sql, val)
            mydb.commit()
            st.success("Record Deleted Successfully!!!")


    elif option == "Query":
        st.subheader("SQL Query Results")

        query_option = st.selectbox(
            "Select a Query",
            (
                "Marka + Modele göre ortalama fiyat",
                "Yakıt tipine göre ortalama fiyat",
                "Şanzıman tipine göre ortalama fiyat",
                "Marka + Modele göre araç sayısı",
                "Şanzımana göre araç sayısı",
                "Yakıt tipine göre araç sayısı",
                "En pahalı 10 araç",
                "En ucuz 10 araç",
                "En düşük kilometreli 10 araç",
                "En yüksek kilometreli 10 araç"
            )
        )

        if query_option == "Marka + Modele göre ortalama fiyat":
            sql = """
            SELECT brand_name, model_name, AVG(price)
            FROM car_details
            GROUP BY brand_name, model_name
            """

        elif query_option == "Yakıt tipine göre ortalama fiyat":
            sql = """
            SELECT fuel_type_name, AVG(price)
            FROM car_details
            GROUP BY fuel_type_name
            """

        elif query_option == "Şanzıman tipine göre ortalama fiyat":
            sql = """
            SELECT transmission_name, AVG(price)
            FROM car_details
            GROUP BY transmission_name
            """

        elif query_option == "Marka + Modele göre araç sayısı":
            sql = """
            SELECT brand_name, model_name, COUNT(*)
            FROM car_details
            GROUP BY brand_name, model_name
            """

        elif query_option == "Şanzımana göre araç sayısı":
            sql = """
            SELECT transmission_name, COUNT(*)
            FROM car_details
            GROUP BY transmission_name
            """

        elif query_option == "Yakıt tipine göre araç sayısı":
            sql = """
            SELECT fuel_type_name, COUNT(*)
            FROM car_details
            GROUP BY fuel_type_name
            """

        elif query_option == "En pahalı 10 araç":
            sql = """
            SELECT *
            FROM car_details
            ORDER BY price DESC
            LIMIT 10
            """

        elif query_option == "En ucuz 10 araç":
            sql = """
            SELECT *
            FROM car_details
            ORDER BY price ASC
            LIMIT 10
            """

        elif query_option == "En düşük kilometreli 10 araç":
            sql = """
            SELECT *
            FROM car_details
            ORDER BY km_driven ASC
            LIMIT 10
            """

        elif query_option == "En yüksek kilometreli 10 araç":
            sql = """
            SELECT *
            FROM car_details
            ORDER BY km_driven DESC
            LIMIT 10
            """

        mycursor.execute(sql)
        result = mycursor.fetchall()

        columns = [desc[0] for desc in mycursor.description]
        data = [dict(zip(columns, row)) for row in result]

        st.dataframe(data, width="stretch")
    
    
if __name__=="__main__":
    main()