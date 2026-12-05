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


print("========== STARTING EXTRACTION ==========\n")


users = extract_users()

categories = extract_categories()

products = extract_products()

cart = extract_cart()

cart_items = extract_cart_items()

orders = extract_orders()

order_items = extract_order_items()

reviews = extract_reviews()


print("\n========== EXTRACTION SUMMARY ==========")

print("Users:", len(users))
print("Categories:", len(categories))
print("Products:", len(products))
print("Cart:", len(cart))
print("Cart Items:", len(cart_items))
print("Orders:", len(orders))
print("Order Items:", len(order_items))
print("Reviews:", len(reviews))


print("\n========== SAMPLE DATA ==========")

print("\nUsers:")
print(users.head())

print("\nProducts:")
print(products.head())

print("\nOrders:")
print(orders.head())

print("\nReviews:")
print(reviews.head())


print("\n========== EXTRACTION COMPLETED ==========")