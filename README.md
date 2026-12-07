# Package Delivery Database Project

## 1. Project Information
- Course: CSC 4710
- Group: 16
- Group Members:
  - Rayna Alexandre-Petrie
  - Brooke Hasty
  - Jeanette Miranda
- Semester: Fall 2026

## 2. Project Overview
The Package Delivery Database is a relational database system designed to manage and track package shipments for a delivery company. The system stores information about customers, packages, shipping services, vehicles, facilities, package movements, and deliveries.

The database uses Python and SQLite to create, populate, manage, and retrieve information. SQL queries are implemented to analyze shipping activity, track packages, identify late deliveries, handle transportation incidents, and generate monthly customer bills. 

## 3. Project Objective
The objective of this project is to design and implement a relational database system that efficiently manages package delivery operations. Our group intended to create a centralized database that stores and organizes information about customers, packages, shipping services, vehicles, facilities, package movements, and deliveries.

Using Python and SQLite, we aimed to maintain data integrity, track package shipments, identify customers and recipients affected by transportation accidents, analyze shipping activity, detect late deliveries, and generate monthly customer billing reports. Additionally, the project demonstrates the practical application of relational database concepts, including primary keys, foreign keys, constraints, table relationships, SQL queries, and indexing.

## 4. Technologies Used
- Python - Database creation, data insertion, testing, query execution
- SQL - Data definition, retrieval, and analysis
- SQLite - Relational database management system
- VS Code - Development environment
- GitHub - Project collaboration

## 5. Database Design
Our database was designed using an Entity-Relationship (ER) diagram and a relational schema to organize and manage package delivery information. The ER diagram was created to visually represent the entities, attributes, and relationships within the database. The relational schema was then developed to define the tables, data types, primary keys, foreign keys, and constraints. The database was designed with Third Normal Form (3NF) in mind to reduce data redundancy, maintain data consistency, and improve data organization.

### Database Tables

| Table | Description |
|-------|-------------|
| CUSTOMER | Stores customer information, contact details, and billing addresses. |
| SHIPPING_SERVICE | Stores available shipping service types. |
| PACKAGE | Stores package information, tracking numbers, recipients, shipping charges, and delivery deadlines.  |
| VEHICLE | Stores transportation vehicle information. |
| FACILITY | Stores information about package distribution facilities. |
| PACKAGE_MOVEMENT | Tracks package movements between vehicles and facilities. |
| DELIVERY | Stores delivery information, including delivery timestamps and signatures. |

### Database Relationships
| Tables | Relationship | Description | 
|--------|--------------|-------------|
| CUSTOMER -> PACKAGE | One-to-Many | A customer can send multiple packages, but each package belongs to one sending customer. |
| SHIPPING_SERVICE -> PACKAGE | One-to-Many | A shipping service can be used for multiple packages, but each package uses one shipping service. |
| PACKAGE -> PACKAGE_MOVEMENT | One-to-Many | A package can have multiple movement records throughout its journey. |
| VEHICLE -> PACKAGE_MOVEMENT | One-to-Many | A vehicle can be associated with multiple package movement records. |
| FACILITY -> PACKAGE_MOVEMENT | One-to-Many | A facility can be associated with multiple package movement records. |
| PACKAGE -> DELIVERY | One-to-Zero-or-One | A package can have one delivery record or none if it has not been delivered. |
| VEHICLE -> DELIVERY | One-to-Many | A vehicle can perform multiple deliveries, but each delivery is assigned to one vehicle. |


### Database Constraints
**Primary Keys (PK)**
Each table contains a primary key that uniquely identifies every record.

| Table | Primary Key |
|-------|-------------|
| CUSTOMER | customer_id |
| SHIPPING_SERVICE | service_id |
| PACKAGE | package_id |
| VEHICLE | vehicle_id |
| FACILITY | facility_id |
| PACKAGE_MOVEMENT | movement_id |
| DELIVERY | delivery_id |

**Foreign Keys (FK)**
Foreign keys establish relationships between tables and maintain referential integrity by ensuring that referenced records exist.

| Table | Foreign Key | Referenced Table |
|-------|-------------|------------------|
| PACKAGE | customer_id | CUSTOMER |
| PACKAGE | service_id | SHIPPING_SERVICE |
| PACKAGE_MOVEMENT | package_id | PACKAGE |
| PACKAGE_MOVEMENT | vehicle_id | VEHICLE |
| PACKAGE_MOVEMENT | facility_id | FACILITY |
| DELIVERY | package_id | PACKAGE |
| DELIVERY | vehicle_id | VEHICLE |

**Unique Constraints**
Unique constraints prevent duplicate values in specific columns.

- `CUSTOMER.account_number` – Prevents duplicate customer account numbers.
- `PACKAGE.tracking_number` – Ensures each package has a unique tracking number.
- `VEHICLE.vehicle_number` – Ensures each vehicle has a unique identification number.
- `DELIVERY.package_id` – Prevents multiple delivery records for the same package.

**NOT NULL Constraints**
NOT NULL constraints ensure that required information cannot be left empty. Examples include customer names, tracking numbers, package weights, shipping dates, shipping costs, and delivery timestamps.

**Check Constraints**
Check constraints ensure that stored values satisfy specific conditions. Examples of validation rules used in the database include:

- Package weights must be greater than zero.
- Shipping costs cannot be negative.
- Promised delivery dates cannot occur before shipping dates.
- Package movement end times cannot occur before their start times.
- A package movement must reference either a vehicle or a facility.

Together, these constraints help maintain accurate, consistent, and reliable information throughout the database.

## 6. Project File Structure

| File | Description |
|------|-------------|
| database.py | Establishes the SQLite database connection and enables foreign key enforcement. |
| create_tables.py | Creates the seven relational database tables and their constraints. |
| insert_data.py | Inserts initial sample data into the database. |
| main.py | Initializes the database by calling the table creation and data insertion functions. |
| create_indexes.py | Creates indexes to improve database query performance. |
| Group16_demo_data.py | Generates demonstration data for the required SQL queries. |
| build_final_database.py | Rebuilds and validates the database using the updated table definitions and expanded sample data. |
| Group16_required_queries.sql | Contains the required SQL queries. |
| Group16_run_queries.py | Executes the required SQL queries and displays their results. |
| Group16_query_results.txt | Contains the output of the required SQL queries. |
| package_delivery.db | Contains the final populated SQLite database with constraints, indexes, and sample data. |
| test_database.py | Checks database tables, record counts, and foreign key integrity. |

## 7. Installation and Setup

### Prerequisites
The following software is required or recommended to run the project:

- **Python 3.11 or later** – Used to create, populate, and interact with the database.
- **SQLite** – Used to store and manage database records. SQLite is included with Python through the built-in `sqlite3` module.
- **Visual Studio Code** – Used to view, edit, and execute project files.


### Setup Instructions

**Step 1: Download the Project**
Clone the GitHub repository using the following command:

```bash
git clone https://github.com/jmiranda777/Package-Delivery-Database.git
```

Alternatively, visit the GitHub repository, select **Code → Download ZIP**, and extract the downloaded folder.

**Step 2: Open the Project Folder**
1. Open Visual Studio Code.
2. Select **File → Open Folder**.
3. Locate and select the downloaded `Package-Delivery-Database` folder.

**Step 3: Open the Terminal**
In Visual Studio Code, select **Terminal → New Terminal**. Ensure that the terminal is located inside the project folder.

**Step 4: Verify Python Installation**
Run the following command to verify that Python is installed:

```bash
python --version
```

Once Python has been verified, the project is ready to run.

## 8. How to Run the Project

### Database Creation
To create or rebuild the database from scratch, run the following command:

```bash
python build_final_database.py
```
This script automatically creates all seven database tables, inserts demonstration data, verifies database integrity and record counts, and generates `package_delivery_FINAL.db`.

The original `package_delivery.db` remains unchanged.

### Database Testing
To test the original database, run the following command:

```bash
python test_database.py
```

This script displays the database tables, verifies record counts, and checks for foreign key violations to help ensure data integrity.

The final database is also validated during the execution of `build_final_database.py`.

### Executing SQL Queries
To execute all ten required SQL queries against the final database, run:

```bash
python Group16_run_queries.py package_delivery_FINAL.db
```

The query results will be displayed in the terminal. These queries cover transportation accidents, customer shipping activity, shipping charges, late deliveries, and monthly customer billing.

To save the query results to a text file, run:

```bash
python Group16_run_queries.py package_delivery_FINAL.db > Group16_query_results.txt
```

### Creating Indexes
To create database indexes, run the following command:

```bash
python create_indexes.py
```

The indexes are designed to improve query performance when retrieving customer shipments, searching shipping dates, and tracking vehicle movements.

The indexes include:

- `idx_package_customer` – Improves customer-related package searches.
- `idx_package_ship_date` – Improves searches based on shipping dates.
- `idx_movement_vehicle_time` – Improves vehicle movement and time-based searches.

By default, this script creates indexes in the original `package_delivery.db` database.

## 9. Required SQL Queries

### Query 1: Truck Accident Investigation
- 1A: Identifies customers whose package were abroad truck 1721 at the time of an accident.
- 1B: Identifies recipients whose packages were abroad truck 1721 at the time of an accident.
- 1C: Identifies the last successful delivery made by truck 1721 before the accident.

### Query 2: Customer Shipping Volume
Identifies the customer who shipped the most packages during the specified past year reporting period.

### Query 3: Customer Shipping Charges
Identifies the customer with the largest shipping charges during the specified past-year reporting period.

### Query 4: Customer Street Analysis
Identifies the street with the greatest number of customers.

### Query 5: Late Deliveries
Identifies packages delivered after their promised delivery timestamps.

### Query 6: Monthly Billing
- 6A: Generates simple monthly customer bills.
- 6B: Generates monthly customer bills grouped by shipping service type.
- 6C: Generates itemized monthly customer bills.

## 10. Database Indexing and Optimization
The project includes indexes designed to improve query performance when searching customer shipments, shipping dates, and vehicle movement records.

## 11. Testing and Validation
The database was tested to ensure that all tables were created correctly, data was inserted successfully, and SQL queries produced consistent results.

The following tests were performed:

- **Database Creation:** Verified that all seven tables were successfully created.
- **Data Insertion:** Confirmed that all 41 records were inserted correctly.
- **Data Integrity:** Checked database integrity and foreign key relationships.
- **SQL Queries:** Successfully executed all ten required SQL queries without errors.
- **Calculation Accuracy:** Verified shipping charges, late delivery calculations, and monthly billing totals.
- **Debugging:** Resolved a database connection issue that prevented temporary files from being deleted.

The testing results confirmed that the database functions successfully with the demonstration dataset.

## 12. Conclusion
The Package Delivery Database demonstrates the practical application of relational database design, SQL queries, database constraints, and Python programming. The system provides an organized approach to managing package delivery operations while supporting shipment tracking, customer analysis, transportation incident reporting, and monthly billing. This project demonstrates how relational databases can be used to solve real-world transportation and logistics problems.
