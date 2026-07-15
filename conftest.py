import pytest
import sqlite3


@pytest.fixture(scope="session", autouse=True)
def setup_database():

    connection = sqlite3.connect(
        "qaflex_database.db"
    )

    cursor = connection.cursor()

    # Clear old data
    cursor.execute("DROP TABLE IF EXISTS users")
    cursor.execute("DROP TABLE IF EXISTS products")

    # Create tables
    cursor.execute("""
    CREATE TABLE users (
        user_id INTEGER PRIMARY KEY,
        name TEXT,
        email TEXT,
        role TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE products (
        product_id INTEGER PRIMARY KEY,
        product_name TEXT,
        price REAL
    )
    """)

    # Insert test data
    cursor.execute("""
    INSERT INTO users VALUES
    (1, 'Abd', 'abd@test.com', 'QA Engineer')
    """)

    cursor.execute("""
    INSERT INTO products VALUES
    (1, 'Laptop', 1200)
    """)

    connection.commit()

    connection.close()

    yield