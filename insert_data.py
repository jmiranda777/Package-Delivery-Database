from database import connect_db

def insert_data():
    connection = connect_db()
    cursor = connection.cursor()

    # INSERT IN CUSTOMER
    cursor.execute("""
        INSERT INTO CUSTOMER
        (customer_id, customer_name, phone, email, street_address,
        city, state, zip_code, account_type, account_number)
        VALUES
        (1, 'John Smith', '4045551234', 'john@email.com',
        '123 Main Street', 'Atlanta', 'GA', '30303',
        'Business', 'AC1001')
    """)

    # INSERT IN SHIPPING_SERVICE
    cursor.execute("""
        INSERT INTO SHIPPING_SERVICE
        (service_id, service_name, estimated_days, base_rate)
        VALUES
        (1, 'Standard Shipping', 5, 8.99),
        (2, 'Express Shipping', 2, 15.99),
        (3, 'Overnight Shipping', 1, 24.99)
    """)

    # INSERT INTO VEHICLE
    cursor.execute("""
        INSERT INTO VEHICLE
        (vehicle_id, vehicle_number, vehicle_type, vehicle_status)
        VALUES
        (1, 'TRK100', 'Truck', 'Available'),
        (2, 'VAN200', 'Van', 'In Transit')
    """)

    # INSERT INTO FACILITY
    cursor.execute("""
        INSERT INTO FACILITY
        (facility_id, facility_name, facility_type, city, state)
        VALUES
        (1, 'Atlanta Distribution Center', 'Distribution Center', 'Atlanta', 'GA'),
        (2, 'Macon Shipping Center', 'Shipping Center', 'Macon', 'GA')
    """) 

    # INSERT INTO PACKAGE
    cursor.execute("""
        INSERT INTO PACKAGE
        (package_id, tracking_number, customer_id, service_id,
        recipient_name, recipient_address, recipient_phone,
        package_type, description, weight, ship_date,
        promised_delivery, status, shipping_cost,
        payment_method, payment_status, hazardous_flag,
        customs_description, declared_value)
        VALUES
        (1, 'PKG10001', 1, 1, 'Sarah Johnson',
        '456 Oak Street, Macon, GA', '4785551234',
        'Box', 'Clothing', 5.5, '2026-11-25 09:00:00',
        '2026-11-30 17:00:00', 'In Transit', 8.99,
        'Credit Card', 'Paid', 0, NULL, 75.00)
    """)

    # INSERT INTO PACKAGE_MOVEMENT
    cursor.execute("""
        INSERT INTO PACKAGE_MOVEMENT
        (movement_id, package_id, vehicle_id, facility_id,
        start_time, end_time)
        VALUES
        (1, 1, NULL, 1, '2026-11-25 10:00:00', NULL),
        (2, 1, 1, NULL, '2026-11-25 14:00:00', NULL)
    """)

    # INSERT INTO DELIVERY
    cursor.execute("""
        INSERT INTO DELIVERY
        (delivery_id, package_id, vehicle_id, delivered_at,
        delivery_status, signed_by)
        VALUES
        (1, 1, 1, '2026-11-30 15:30:00',
        'Delivered', 'Sarah Johnson')
    """)

    connection.commit()
    connection.close()

    print("Data inserted successfully.")

if __name__ == "__main__":
    insert_data() 
