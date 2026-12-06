from database import connect_db

def create_tables():
    connection = connect_db()
    cursor = connection.cursor()

    # CUSTOMER TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS CUSTOMER (
        customer_id INTEGER PRIMARY KEY,
        customer_name VARCHAR(100) NOT NULL,
        phone VARCHAR(20),
        email VARCHAR(100),
        street_address VARCHAR(150) NOT NULL,
        city VARCHAR(50) NOT NULL,
        state VARCHAR(50),
        zip_code VARCHAR(15),
        account_type VARCHAR(20) NOT NULL,
        account_number VARCHAR(30) UNIQUE

    )
    """)

    # SHIPPING_SERVICE TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS SHIPPING_SERVICE (
        service_id INTEGER PRIMARY KEY,
        service_name VARCHAR(50) NOT NULL,
        estimated_days INTEGER,
        base_rate DECIMAL(10,2) NOT NULL,

        CHECK (base_rate >= 0)
    )
    """)

    # VEHICLE TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS VEHICLE (
        vehicle_id INTEGER PRIMARY KEY,
        vehicle_number VARCHAR(20) UNIQUE NOT NULL,
        vehicle_type VARCHAR(20) NOT NULL,
        vehicle_status VARCHAR(30)
     
    )
    """)

    # FACILITY TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS FACILITY (
        facility_id INTEGER PRIMARY KEY,
        facility_name VARCHAR(100) NOT NULL,
        facility_type VARCHAR(30) NOT NULL,
        city VARCHAR(50),
        state VARCHAR(50)

    )
    """)

    # PACKAGE TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS PACKAGE (
        package_id INTEGER PRIMARY KEY,
        tracking_number VARCHAR(30) UNIQUE NOT NULL,
        customer_id INTEGER NOT NULL,
        service_id INTEGER NOT NULL,
        recipient_name VARCHAR(100) NOT NULL,
        recipient_address VARCHAR(200) NOT NULL,
        recipient_phone VARCHAR(20),
        package_type VARCHAR(30),
        description VARCHAR(255),
        weight DECIMAL(8,2) NOT NULL,
        ship_date DATETIME NOT NULL,
        promised_delivery DATETIME NOT NULL,
        status VARCHAR(30) NOT NULL,
        shipping_cost DECIMAL (10,2) NOT NULL,
        payment_method VARCHAR(20),
        payment_status VARCHAR(20),
        hazardous_flag BOOLEAN,
        customs_description VARCHAR(255),
        declared_value DECIMAL(10,2),

        FOREIGN KEY (customer_id)
            REFERENCES CUSTOMER(customer_id),
                
        FOREIGN KEY (service_id)
            REFERENCES SHIPPING_SERVICE(service_id),

        CHECK (weight > 0),
                   
         CHECK (shipping_cost >= 0),
                   
        CHECK (promised_delivery >= ship_date)
    )
    """)

    # PACKAGE_MOVEMENT TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS PACKAGE_MOVEMENT (
        movement_id INTEGER PRIMARY KEY,
        package_id INTEGER NOT NULL,
        vehicle_id INTEGER NULL,
        facility_id INTEGER NULL,
        start_time DATETIME NOT NULL,
        end_time DATETIME NULL,

        FOREIGN KEY (package_id)
            REFERENCES PACKAGE(package_id),
                   
        FOREIGN KEY (vehicle_id)
            REFERENCES VEHICLE(vehicle_id),
                   
        FOREIGN KEY (facility_id)
            REFERENCES FACILITY(facility_id),

        CHECK (
            end_time IS NULL
            OR end_time > start_time
        ),
                   
        CHECK (
            (vehicle_id IS NOT NULL AND facility_id IS NULL)
            OR
            (vehicle_id IS NULL AND facility_id IS NOT NULL)
        )
    )
    """)

    # DELIVERY TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS DELIVERY (
        delivery_id INTEGER PRIMARY KEY,
        package_id INTEGER UNIQUE NOT NULL,
        vehicle_id INTEGER NOT NULL,
        delivered_at DATETIME NOT NULL,
        delivery_status VARCHAR(30) NOT NULL,
        signed_by VARCHAR(100),

        FOREIGN KEY (package_id)
            REFERENCES PACKAGE(package_id),
                   
        FOREIGN KEY (vehicle_id)
            REFERENCES VEHICLE(vehicle_id)
    )      
    """)

    connection.commit()
    connection.close()

    print("All seven tables have been successfully created.")
