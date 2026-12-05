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

from project.ecommerce.ETL.load import load_data, engine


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

users = transform_users(users)

categories = transform_categories(categories)

products = transform_products(products)

cart = transform_cart(cart)

cart_items = transform_cart_items(cart_items)

orders = transform_orders(orders)

order_items = transform_order_items(order_items)

reviews = transform_reviews(reviews)


# =====================================================
# LOAD USERS
# =====================================================

print("\n========== LOADING USERS ==========\n")

load_data(
    users,
    "users"
)


# =====================================================
# LOAD CATEGORIES
# =====================================================

print("\n========== LOADING CATEGORIES ==========\n")

load_data(
    categories,
    "categories"
)


# =====================================================
# LOAD PRODUCTS
# =====================================================

print("\n========== LOADING PRODUCTS ==========\n")

load_data(
    products,
    "products"
)


# =====================================================
# LOAD CART
# =====================================================

print("\n========== LOADING CART ==========\n")

load_data(
    cart,
    "cart"
)


# =====================================================
# LOAD CART ITEMS
# =====================================================

print("\n========== LOADING CART ITEMS ==========\n")

load_data(
    cart_items,
    "cart_items"
)


# =====================================================
# LOAD ORDERS
# =====================================================

print("\n========== LOADING ORDERS ==========\n")

load_data(
    orders,
    "orders"
)


# =====================================================
# LOAD ORDER ITEMS
# =====================================================

print("\n========== LOADING ORDER ITEMS ==========\n")

load_data(
    order_items,
    "order_items"
)


# =====================================================
# LOAD REVIEWS
# =====================================================

print("\n========== LOADING REVIEWS ==========\n")

load_data(
    reviews,
    "reviews"
)


# =====================================================
# VERIFY LOADED DATA
# =====================================================

print("\n========================================")
print("       VERIFYING LOADED DATA")
print("========================================")


loaded_users = pd.read_sql(
    "SELECT * FROM users",
    engine
)

loaded_categories = pd.read_sql(
    "SELECT * FROM categories",
    engine
)

loaded_products = pd.read_sql(
    "SELECT * FROM products",
    engine
)

loaded_cart = pd.read_sql(
    "SELECT * FROM cart",
    engine
)

loaded_cart_items = pd.read_sql(
    "SELECT * FROM cart_items",
    engine
)

loaded_orders = pd.read_sql(
    "SELECT * FROM orders",
    engine
)

loaded_order_items = pd.read_sql(
    "SELECT * FROM order_items",
    engine
)

loaded_reviews = pd.read_sql(
    "SELECT * FROM reviews",
    engine
)


# =====================================================
# DISPLAY ROW COUNTS
# =====================================================

print("\n========== LOADED ROW COUNTS ==========\n")

print(
    "Users       :",
    len(loaded_users)
)

print(
    "Categories  :",
    len(loaded_categories)
)

print(
    "Products    :",
    len(loaded_products)
)

print(
    "Cart        :",
    len(loaded_cart)
)

print(
    "Cart Items  :",
    len(loaded_cart_items)
)

print(
    "Orders      :",
    len(loaded_orders)
)

print(
    "Order Items :",
    len(loaded_order_items)
)

print(
    "Reviews     :",
    len(loaded_reviews)
)


# =====================================================
# DISPLAY DATA
# =====================================================

print("\n========== LOADED USERS ==========\n")

print(
    loaded_users.to_string(index=False)
)


print("\n========== LOADED CATEGORIES ==========\n")

print(
    loaded_categories.to_string(index=False)
)


print("\n========== LOADED PRODUCTS ==========\n")

print(
    loaded_products.to_string(index=False)
)


print("\n========== LOADED CART ==========\n")

print(
    loaded_cart.to_string(index=False)
)


print("\n========== LOADED CART ITEMS ==========\n")

print(
    loaded_cart_items.to_string(index=False)
)


print("\n========== LOADED ORDERS ==========\n")

print(
    loaded_orders.to_string(index=False)
)


print("\n========== LOADED ORDER ITEMS ==========\n")

print(
    loaded_order_items.to_string(index=False)
)


print("\n========== LOADED REVIEWS ==========\n")

print(
    loaded_reviews.to_string(index=False)
)


print("\n========================================")
print("          LOAD TEST COMPLETED")
print("========================================")