import pandas as pd


# =========================
# VALIDATE USERS
# =========================

def validate_users(df):

    errors = []

    if df["user_id"].isnull().any():
        errors.append("User ID contains NULL values")

    if df["email"].isnull().any():
        errors.append("Email contains NULL values")

    if df["email"].duplicated().any():
        errors.append("Duplicate email addresses found")

    return errors


# =========================
# VALIDATE CATEGORIES
# =========================

def validate_categories(df):

    errors = []

    if df["category_id"].isnull().any():
        errors.append("Category ID contains NULL values")

    if df["category_name"].isnull().any():
        errors.append("Category name contains NULL values")

    return errors


# =========================
# VALIDATE PRODUCTS
# =========================

def validate_products(df):

    errors = []

    if df["product_id"].isnull().any():
        errors.append("Product ID contains NULL values")

    if (df["price"] < 0).any():
        errors.append("Product price cannot be negative")

    if (df["stock"] < 0).any():
        errors.append("Product stock cannot be negative")

    return errors


# =========================
# VALIDATE CART
# =========================

def validate_cart(df):

    errors = []

    if df["cart_id"].isnull().any():
        errors.append("Cart ID contains NULL values")

    if df["user_id"].isnull().any():
        errors.append("Cart user ID contains NULL values")

    return errors


# =========================
# VALIDATE CART ITEMS
# =========================

def validate_cart_items(df):

    errors = []

    if df["cart_item_id"].isnull().any():
        errors.append("Cart Item ID contains NULL values")

    if (df["quantity"] <= 0).any():
        errors.append("Cart quantity must be greater than 0")

    return errors


# =========================
# VALIDATE ORDERS
# =========================

def validate_orders(df):

    errors = []

    if df["order_id"].isnull().any():
        errors.append("Order ID contains NULL values")

    if df["user_id"].isnull().any():
        errors.append("Order user ID contains NULL values")

    if (df["total_amount"] < 0).any():
        errors.append("Order amount cannot be negative")

    valid_status = [
        "pending",
        "confirmed",
        "shipped",
        "delivered",
        "cancelled"
    ]

    invalid_status = ~df["status"].isin(valid_status)

    if invalid_status.any():
        errors.append("Invalid order status found")

    return errors


# =========================
# VALIDATE ORDER ITEMS
# =========================

def validate_order_items(df):

    errors = []

    if df["order_item_id"].isnull().any():
        errors.append("Order Item ID contains NULL values")

    if (df["quantity"] <= 0).any():
        errors.append("Order item quantity must be greater than 0")

    if (df["price"] < 0).any():
        errors.append("Order item price cannot be negative")

    return errors


# =========================
# VALIDATE REVIEWS
# =========================

def validate_reviews(df):

    errors = []

    if df["review_id"].isnull().any():
        errors.append("Review ID contains NULL values")

    invalid_rating = (
        (df["rating"] < 1) |
        (df["rating"] > 5)
    )

    if invalid_rating.any():
        errors.append("Rating must be between 1 and 5")

    return errors


# =========================
# COMMON VALIDATION
# =========================

def check_validation(table_name, df, validation_function):

    errors = validation_function(df)

    if errors:

        print(f"\n Validation failed: {table_name}")

        for error in errors:
            print("   -", error)

        return False

    print(
        f"✅ Validation passed: "
        f"{table_name} ({len(df)} rows)"
    )

    return True