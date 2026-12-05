from fastapi import FastAPI

from router import auth
from router import user
from router import category
from router import product
from router import cart
from router import order
from router import review


app = FastAPI(
    title="E-Commerce API",
    description="E-Commerce Management and Analytics API",
    version="1.0.0"
)


# Authentication
app.include_router(auth.router)

# Users
app.include_router(user.router)

# Categories
app.include_router(category.router)

# Products
app.include_router(product.router)

# Cart
app.include_router(cart.router)

# Orders
app.include_router(order.router)

# Reviews
app.include_router(review.router)


@app.get("/")
def home():

    return {
        "message": "E-Commerce API is running successfully"
    }