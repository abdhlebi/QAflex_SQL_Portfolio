from database.db_connection import DatabaseConnection


db = DatabaseConnection()


def test_verify_user_exists():

    result = db.execute_query(
        "SELECT * FROM users WHERE user_id = 1"
    )

    assert result is not None

    assert result[0][1] == "Abd"


def test_verify_product_exists():

    result = db.execute_query(
        "SELECT * FROM products WHERE product_id = 1"
    )

    assert result is not None

    assert result[0][1] == "Laptop"


def test_users_count():

    result = db.execute_query(
        "SELECT COUNT(*) FROM users"
    )

    assert result[0][0] >= 1


def test_product_user_join():

    result = db.execute_query("""
        SELECT 
            users.name,
            products.product_name
        FROM users
        JOIN products
        ON users.user_id = products.product_id
    """)

    assert result[0][0] == "Abd"

    assert result[0][1] == "Laptop"