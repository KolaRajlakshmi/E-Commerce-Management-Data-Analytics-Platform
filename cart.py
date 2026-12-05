from fastapi import APIRouter, HTTPException
from connection import get_connection
from schema.cart import CartCreate, CartItemCreate

router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)


# CREATE CART
@router.post("/")
def create_cart(cart: CartCreate):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        query = """
        INSERT INTO cart
        (
            user_id,
            created_at
        )
        VALUES (%s, NOW())
        """

        cursor.execute(
            query,
            (cart.user_id,)
        )

        connection.commit()

        return {
            "message": "Cart created successfully",
            "cart_id": cursor.lastrowid
        }

    except Exception as e:
        connection.rollback()

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    finally:
        cursor.close()
        connection.close()


# ADD PRODUCT TO CART
@router.post("/items")
def add_cart_item(item: CartItemCreate):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        query = """
        INSERT INTO cart_items
        (
            cart_id,
            product_id,
            quantity
        )
        VALUES (%s, %s, %s)
        """

        cursor.execute(
            query,
            (
                item.cart_id,
                item.product_id,
                item.quantity
            )
        )

        connection.commit()

        return {
            "message": "Product added to cart",
            "cart_item_id": cursor.lastrowid
        }

    except Exception as e:
        connection.rollback()

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    finally:
        cursor.close()
        connection.close()


# GET CART DETAILS
@router.get("/{cart_id}")
def get_cart(cart_id: int):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        query = """
        SELECT
            ci.cart_item_id,
            ci.cart_id,
            ci.product_id,
            p.name AS product_name,
            p.price,
            ci.quantity,
            (p.price * ci.quantity) AS subtotal
        FROM cart_items ci
        JOIN products p
            ON ci.product_id = p.product_id
        WHERE ci.cart_id = %s
        """

        cursor.execute(query, (cart_id,))

        items = cursor.fetchall()

        return {
            "cart_id": cart_id,
            "items": items
        }

    finally:
        cursor.close()
        connection.close()


# DELETE CART ITEM
@router.delete("/items/{cart_item_id}")
def delete_cart_item(cart_item_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            DELETE FROM cart_items
            WHERE cart_item_id = %s
            """,
            (cart_item_id,)
        )

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Cart item not found"
            )

        connection.commit()

        return {
            "message": "Cart item deleted successfully"
        }

    finally:
        cursor.close()
        connection.close()