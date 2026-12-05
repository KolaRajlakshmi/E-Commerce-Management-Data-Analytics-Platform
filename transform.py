import pandas as pd


# =========================
# TRANSFORM USERS
# =========================

def transform_users(df):

    df = df.copy()

    # Remove duplicate users
    df = df.drop_duplicates(subset=["user_id"])

    # Clean text columns
    df["name"] = df["name"].fillna("Unknown").str.strip()
    df["email"] = df["email"].fillna("Unknown").str.strip().str.lower()
    df["phone"] = df["phone"].fillna("Unknown").str.strip()
    df["role"] = df["role"].fillna("customer").str.strip().str.lower()

    # Convert date
    df["created_at"] = pd.to_datetime(
        df["created_at"],
        errors="coerce"
    )

    return df


# =========================
# TRANSFORM CATEGORIES
# =========================

def transform_categories(df):

    df = df.copy()

    df = df.drop_duplicates(subset=["category_id"])

    df["category_name"] = (
        df["category_name"]
        .fillna("Unknown")
        .str.strip()
    )

    df["description"] = (
        df["description"]
        .fillna("No description")
        .str.strip()
    )

    return df


# =========================
# TRANSFORM PRODUCTS
# =========================

def transform_products(df):

    df = df.copy()

    df = df.drop_duplicates(subset=["product_id"])

    df["name"] = df["name"].fillna("Unknown").str.strip()

    df["description"] = (
        df["description"]
        .fillna("No description")
        .str.strip()
    )

    # Convert numeric columns
    df["price"] = pd.to_numeric(
        df["price"],
        errors="coerce"
    )

    df["stock"] = pd.to_numeric(
        df["stock"],
        errors="coerce"
    )

    # Fill missing values
    df["price"] = df["price"].fillna(0)
    df["stock"] = df["stock"].fillna(0)

    df["status"] = (
        df["status"]
        .fillna("inactive")
        .str.strip()
        .str.lower()
    )

    df["created_at"] = pd.to_datetime(
        df["created_at"],
        errors="coerce"
    )

    return df


# =========================
# TRANSFORM CART
# =========================

def transform_cart(df):

    df = df.copy()

    df = df.drop_duplicates(subset=["cart_id"])

    df["created_at"] = pd.to_datetime(
        df["created_at"],
        errors="coerce"
    )

    return df


# =========================
# TRANSFORM CART ITEMS
# =========================

def transform_cart_items(df):

    df = df.copy()

    df = df.drop_duplicates(subset=["cart_item_id"])

    df["quantity"] = pd.to_numeric(
        df["quantity"],
        errors="coerce"
    )

    df["quantity"] = df["quantity"].fillna(0)

    return df


# =========================
# TRANSFORM ORDERS
# =========================

def transform_orders(df):

    df = df.copy()

    df = df.drop_duplicates(subset=["order_id"])

    df["total_amount"] = pd.to_numeric(
        df["total_amount"],
        errors="coerce"
    )

    df["total_amount"] = df["total_amount"].fillna(0)

    df["status"] = (
        df["status"]
        .fillna("pending")
        .str.strip()
        .str.lower()
    )

    df["shipping_address"] = (
        df["shipping_address"]
        .fillna("Not provided")
        .str.strip()
    )

    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce"
    )

    return df


# =========================
# TRANSFORM ORDER ITEMS
# =========================

def transform_order_items(df):

    df = df.copy()

    df = df.drop_duplicates(
        subset=["order_item_id"]
    )

    df["quantity"] = pd.to_numeric(
        df["quantity"],
        errors="coerce"
    )

    df["price"] = pd.to_numeric(
        df["price"],
        errors="coerce"
    )

    df["quantity"] = df["quantity"].fillna(0)
    df["price"] = df["price"].fillna(0)

    # Calculate item total
    df["item_total"] = (
        df["quantity"] * df["price"]
    )

    return df


# =========================
# TRANSFORM REVIEWS
# =========================

def transform_reviews(df):

    df = df.copy()

    df = df.drop_duplicates(
        subset=["review_id"]
    )

    df["rating"] = pd.to_numeric(
        df["rating"],
        errors="coerce"
    )

    # Keep rating between 1 and 5
    df["rating"] = df["rating"].clip(
        lower=1,
        upper=5
    )

    df["comment"] = (
        df["comment"]
        .fillna("No comment")
        .str.strip()
    )

    df["created_at"] = pd.to_datetime(
        df["created_at"],
        errors="coerce"
    )

    return df