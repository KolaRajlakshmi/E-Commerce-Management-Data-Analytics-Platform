import pandas as pd

from project.ecommerce.ETL.extract import (
    extract_users,
    extract_categories,
    extract_products,
    extract_cart,
    extract_cart_items,
    extract_orders,
    extract_order_items,
    extract_reviews
)

from project.ecommerce.ETL.transform import (
    transform_users,
    transform_categories,
    transform_products,
    transform_cart,
    transform_cart_items,
    transform_orders,
    transform_order_items,
    transform_reviews
)


pd.set_option("display.max_columns", None)


# =====================================================
# EXTRACT
# =====================================================

print("\n========== EXTRACTING DATA ==========\n")

users = extract_users()

categories = extract_categories()

products = extract_products()

cart = extract_cart()

cart_items = extract_cart_items()

orders = extract_orders()

order_items = extract_order_items()

reviews = extract_reviews()


# =====================================================
# TRANSFORM
# =====================================================

print("\n========== TRANSFORMING DATA ==========\n")

users_transformed = transform_users(users)

categories_transformed = transform_categories(categories)

products_transformed = transform_products(products)

cart_transformed = transform_cart(cart)

cart_items_transformed = transform_cart_items(cart_items)

orders_transformed = transform_orders(orders)

order_items_transformed = transform_order_items(order_items)

reviews_transformed = transform_reviews(reviews)


# =====================================================
# USERS
# =====================================================

print("\n========== TRANSFORMED USERS ==========\n")

print(
    users_transformed.to_string(index=False)
)

print("\nShape:")

print(users_transformed.shape)

print("\nColumns:")

print(users_transformed.columns.tolist())


# =====================================================
# CATEGORIES
# =====================================================

print("\n========== TRANSFORMED CATEGORIES ==========\n")

print(
    categories_transformed.to_string(index=False)
)

print("\nShape:")

print(categories_transformed.shape)

print("\nColumns:")

print(categories_transformed.columns.tolist())


# =====================================================
# PRODUCTS
# =====================================================

print("\n========== TRANSFORMED PRODUCTS ==========\n")

print(
    products_transformed.to_string(index=False)
)

print("\nShape:")

print(products_transformed.shape)

print("\nColumns:")

print(products_transformed.columns.tolist())


# =====================================================
# CART
# =====================================================

print("\n========== TRANSFORMED CART ==========\n")

print(
    cart_transformed.to_string(index=False)
)

print("\nShape:")

print(cart_transformed.shape)

print("\nColumns:")

print(cart_transformed.columns.tolist())


# =====================================================
# CART ITEMS
# =====================================================

print("\n========== TRANSFORMED CART ITEMS ==========\n")

print(
    cart_items_transformed.to_string(index=False)
)

print("\nShape:")

print(cart_items_transformed.shape)

print("\nColumns:")

print(cart_items_transformed.columns.tolist())


# =====================================================
# ORDERS
# =====================================================

print("\n========== TRANSFORMED ORDERS ==========\n")

print(
    orders_transformed.to_string(index=False)
)

print("\nShape:")

print(orders_transformed.shape)

print("\nColumns:")

print(orders_transformed.columns.tolist())


# =====================================================
# ORDER ITEMS
# =====================================================

print("\n========== TRANSFORMED ORDER ITEMS ==========\n")

print(
    order_items_transformed.to_string(index=False)
)

print("\nShape:")

print(order_items_transformed.shape)

print("\nColumns:")

print(order_items_transformed.columns.tolist())


# =====================================================
# REVIEWS
# =====================================================

print("\n========== TRANSFORMED REVIEWS ==========\n")

print(
    reviews_transformed.to_string(index=False)
)

print("\nShape:")

print(reviews_transformed.shape)

print("\nColumns:")

print(reviews_transformed.columns.tolist())


# =====================================================
# SUMMARY
# =====================================================

print("\n========================================")
print("       TRANSFORMATION COMPLETED")
print("========================================")

print(f"Users       : {len(users_transformed)} rows")
print(f"Categories  : {len(categories_transformed)} rows")
print(f"Products    : {len(products_transformed)} rows")
print(f"Cart        : {len(cart_transformed)} rows")
print(f"Cart Items  : {len(cart_items_transformed)} rows")
print(f"Orders      : {len(orders_transformed)} rows")
print(f"Order Items : {len(order_items_transformed)} rows")
print(f"Reviews     : {len(reviews_transformed)} rows")