import pandas as pd
from sqlalchemy import create_engine


# =========================
# DATABASE CONNECTION
# =========================

DB_USER = "root"
DB_PASSWORD = "YOUR_PASSWORD"
DB_HOST = "localhost"
DB_NAME = "analytics_ecommerce"


engine = create_engine(
    f"mysql+mysqlconnector://"
    f"{DB_USER}:{DB_PASSWORD}@"
    f"{DB_HOST}/{DB_NAME}"
)


# =========================
# LOAD FUNCTION
# =========================

def load_data(df, table_name):

    try:

        df.to_sql(
            name=table_name,
            con=engine,
            if_exists="replace",
            index=False
        )

        print(
            f"✅ {table_name} loaded successfully: "
            f"{len(df)} rows"
        )

    except Exception as e:

        print(
            f"❌ Error loading {table_name}: {e}"
        )


# =========================
# LOAD ALL TABLES
# =========================

def load_all(
    users,
    categories,
    products,
    cart,
    cart_items,
    orders,
    order_items,
    reviews
):

    load_data(users, "users")
    load_data(categories, "categories")
    load_data(products, "products")
    load_data(cart, "cart")
    load_data(cart_items, "cart_items")
    load_data(orders, "orders")
    load_data(order_items, "order_items")
    load_data(reviews, "reviews")