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

from project.ecommerce.ETL.validate import (
    validate_users,
    validate_categories,
    validate_products,
    validate_cart,
    validate_cart_items,
    validate_orders,
    validate_order_items,
    validate_reviews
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

users = transform_users(users)

categories = transform_categories(categories)

products = transform_products(products)

cart = transform_cart(cart)

cart_items = transform_cart_items(cart_items)

orders = transform_orders(orders)

order_items = transform_order_items(order_items)

reviews = transform_reviews(reviews)


# =====================================================
# VALIDATE USERS
# =====================================================

print("\n========== VALIDATING USERS ==========\n")

user_errors = validate_users(users)

if user_errors:
    print("❌ Users validation failed")

    for error in user_errors:
        print("-", error)

else:
    print("✅ Users validation passed")


# =====================================================
# VALIDATE CATEGORIES
# =====================================================

print("\n========== VALIDATING CATEGORIES ==========\n")

category_errors = validate_categories(categories)

if category_errors:
    print("❌ Categories validation failed")

    for error in category_errors:
        print("-", error)

else:
    print("✅ Categories validation passed")


# =====================================================
# VALIDATE PRODUCTS
# =====================================================

print("\n========== VALIDATING PRODUCTS ==========\n")

product_errors = validate_products(products)

if product_errors:
    print("❌ Products validation failed")

    for error in product_errors:
        print("-", error)

else:
    print("✅ Products validation passed")


# =====================================================
# VALIDATE CART
# =====================================================

print("\n========== VALIDATING CART ==========\n")

cart_errors = validate_cart(cart)

if cart_errors:
    print("❌ Cart validation failed")

    for error in cart_errors:
        print("-", error)

else:
    print("✅ Cart validation passed")


# =====================================================
# VALIDATE CART ITEMS
# =====================================================

print("\n========== VALIDATING CART ITEMS ==========\n")

cart_item_errors = validate_cart_items(cart_items)

if cart_item_errors:
    print("❌ Cart Items validation failed")

    for error in cart_item_errors:
        print("-", error)

else:
    print("✅ Cart Items validation passed")


# =====================================================
# VALIDATE ORDERS
# =====================================================

print("\n========== VALIDATING ORDERS ==========\n")

order_errors = validate_orders(orders)

if order_errors:
    print("❌ Orders validation failed")

    for error in order_errors:
        print("-", error)

else:
    print("✅ Orders validation passed")


# =====================================================
# VALIDATE ORDER ITEMS
# =====================================================

print("\n========== VALIDATING ORDER ITEMS ==========\n")

order_item_errors = validate_order_items(order_items)

if order_item_errors:
    print("❌ Order Items validation failed")

    for error in order_item_errors:
        print("-", error)

else:
    print("✅ Order Items validation passed")


# =====================================================
# VALIDATE REVIEWS
# =====================================================

print("\n========== VALIDATING REVIEWS ==========\n")

review_errors = validate_reviews(reviews)

if review_errors:
    print("❌ Reviews validation failed")

    for error in review_errors:
        print("-", error)

else:
    print("✅ Reviews validation passed")


# =====================================================
# SUMMARY
# =====================================================

print("\n========================================")
print("       VALIDATION COMPLETED")
print("========================================")

print(
    "Users       :",
    "PASSED" if not user_errors else "FAILED"
)

print(
    "Categories  :",
    "PASSED" if not category_errors else "FAILED"
)

print(
    "Products    :",
    "PASSED" if not product_errors else "FAILED"
)

print(
    "Cart        :",
    "PASSED" if not cart_errors else "FAILED"
)

print(
    "Cart Items  :",
    "PASSED" if not cart_item_errors else "FAILED"
)

print(
    "Orders      :",
    "PASSED" if not order_errors else "FAILED"
)

print(
    "Order Items :",
    "PASSED" if not order_item_errors else "FAILED"
)

print(
    "Reviews     :",
    "PASSED" if not review_errors else "FAILED"
)