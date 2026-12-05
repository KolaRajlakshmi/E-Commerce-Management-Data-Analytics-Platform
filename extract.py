import pandas as pd

from connection import get_connection


# =========================
# EXTRACT USERS
# =========================

def extract_users():

    connection = get_connection()

    query = """
        SELECT
            user_id,
            name,
            email,
            phone,
            role,
            created_at
        FROM users
    """

    df = pd.read_sql(query, connection)

    connection.close()

    print(f"Users extracted successfully: {len(df)} rows")

    return df


# =========================
# EXTRACT CATEGORIES
# =========================

def extract_categories():

    connection = get_connection()

    query = """
        SELECT
            category_id,
            category_name,
            description
        FROM categories
    """

    df = pd.read_sql(query, connection)

    connection.close()

    print(f"Categories extracted successfully: {len(df)} rows")

    return df


# =========================
# EXTRACT PRODUCTS
# =========================

def extract_products():

    connection = get_connection()

    query = """
        SELECT
            product_id,
            category_id,
            name,
            description,
            price,
            stock,
            status,
            created_at
        FROM products
    """

    df = pd.read_sql(query, connection)

    connection.close()

    print(f"Products extracted successfully: {len(df)} rows")

    return df


# =========================
# EXTRACT CART
# =========================

def extract_cart():

    connection = get_connection()

    query = """
        SELECT
            cart_id,
            user_id,
            created_at
        FROM cart
    """

    df = pd.read_sql(query, connection)

    connection.close()

    print(f"Cart extracted successfully: {len(df)} rows")

    return df


# =========================
# EXTRACT CART ITEMS
# =========================

def extract_cart_items():

    connection = get_connection()

    query = """
        SELECT
            cart_item_id,
            cart_id,
            product_id,
            quantity
        FROM cart_items
    """

    df = pd.read_sql(query, connection)

    connection.close()

    print(f"Cart Items extracted successfully: {len(df)} rows")

    return df


# =========================
# EXTRACT ORDERS
# =========================

def extract_orders():

    connection = get_connection()

    query = """
        SELECT
            order_id,
            user_id,
            total_amount,
            status,
            shipping_address,
            order_date
        FROM orders
    """

    df = pd.read_sql(query, connection)

    connection.close()

    print(f"Orders extracted successfully: {len(df)} rows")

    return df


# =========================
# EXTRACT ORDER ITEMS
# =========================

def extract_order_items():

    connection = get_connection()

    query = """
        SELECT
            order_item_id,
            order_id,
            product_id,
            quantity,
            price
        FROM order_items
    """

    df = pd.read_sql(query, connection)

    connection.close()

    print(f"Order Items extracted successfully: {len(df)} rows")

    return df


# =========================
# EXTRACT REVIEWS
# =========================

def extract_reviews():

    connection = get_connection()

    query = """
        SELECT
            review_id,
            user_id,
            product_id,
            rating,
            comment,
            created_at
        FROM reviews
    """

    df = pd.read_sql(query, connection)

    connection.close()

    print(f"Reviews extracted successfully: {len(df)} rows")

    return df