
from database import connect_db

def create_indexes():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_package_customer
        ON PACKAGE(customer_id)
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_package_ship_date
        ON PACKAGE(ship_date)
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_movement_vehicle_time
        ON PACKAGE_MOVEMENT(vehicle_id, start_time, end_time)
    """)

    connection.commit()
    connection.close()

    print("All three indexes created successfully.")

if __name__ == "__main__":
    create_indexes()
