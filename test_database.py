
from database import connect_db

def test_database():
    connection = connect_db()
    cursor = connection.cursor()

    # Check all seven tables exist
    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
    """)

    tables = cursor.fetchall()

    print("Database Tables:")
    for table in tables:
        print(table[0])

    # Check how many records are in each table
    table_names = [
        "CUSTOMER",
        "SHIPPING_SERVICE",
        "PACKAGE",
        "VEHICLE",
        "FACILITY",
        "PACKAGE_MOVEMENT",
        "DELIVERY"
    ]

    print("\nRecord Counts:")

    for table in table_names:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]
        print(f"{table}: {count} records")

    # Check foreign key violations
    cursor.execute("PRAGMA foreign_key_check")
    errors = cursor.fetchall()

    if errors:
        print("\nForeign Key Errors:")
        print(errors)
    else:
        print("\nNo foreign key errors found!")

    connection.close()


if __name__ == "__main__":
    test_database()
