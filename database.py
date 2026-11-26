# Handles connection to the database

import sqlite3

def connect_db():
    connection = sqlite3.connect("package_delivery.db")

    connection.execute("PRAGMA foreign_keys = ON")

    return connection