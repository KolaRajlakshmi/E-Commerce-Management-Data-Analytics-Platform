from fastapi import APIRouter, HTTPException
from connection import get_connection
from schema.order import (
    OrderCreate,
    OrderStatusUpdate,
    OrderItemCreate
)

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


# CREATE ORDER
@router.post("/")
def create_order(order: OrderCreate):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        query = """
        INSERT INTO orders
        (
            user_id,
            total_amount,
            status,
            shipping_address,
            order_date
        )
        VALUES (%s, %s, %s, %s, NOW())
        """

        cursor.execute(
            query,
            (
                order.user_id,
                order.total_amount,
                order.status,
                order.shipping_address
            )
        )

        connection.commit()

        return {
            "message": "Order created successfully",
            "order_id": cursor.lastrowid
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


# ADD ORDER ITEM
@router.post("/items")
def add_order_item(item: OrderItemCreate):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        query = """
        INSERT INTO order_items
        (
            order_id,
            product_id,
            quantity,
            price
        )
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (
                item.order_id,
                item.product_id,
                item.quantity,
                item.price
            )
        )

        connection.commit()

        return {
            "message": "Order item added successfully",
            "order_item_id": cursor.lastrowid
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


# GET ALL ORDERS
@router.get("/")
def get_orders():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        query = """
        SELECT
            o.order_id,
            o.user_id,
            u.name AS customer_name,
            u.email,
            o.total_amount,
            o.status,
            o.shipping_address,
            o.order_date
        FROM orders o
        JOIN users u
            ON o.user_id = u.user_id
        """

        cursor.execute(query)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# GET ORDER BY ID
@router.get("/{order_id}")
def get_order(order_id: int):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        query = """
        SELECT
            o.order_id,
            o.user_id,
            u.name AS customer_name,
            u.email,
            o.total_amount,
            o.status,
            o.shipping_address,
            o.order_date
        FROM orders o
        JOIN users u
            ON o.user_id = u.user_id
        WHERE o.order_id = %s
        """

        cursor.execute(query, (order_id,))

        order = cursor.fetchone()

        if not order:
            raise HTTPException(
                status_code=404,
                detail="Order not found"
            )

        return order

    finally:
        cursor.close()
        connection.close()


# GET ORDER ITEMS
@router.get("/{order_id}/items")
def get_order_items(order_id: int):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        query = """
        SELECT
            oi.order_item_id,
            oi.order_id,
            oi.product_id,
            p.name AS product_name,
            oi.quantity,
            oi.price,
            (oi.quantity * oi.price) AS line_total
        FROM order_items oi
        JOIN products p
            ON oi.product_id = p.product_id
        WHERE oi.order_id = %s
        """

        cursor.execute(query, (order_id,))

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# UPDATE ORDER STATUS
@router.put("/{order_id}/status")
def update_order_status(
    order_id: int,
    order: OrderStatusUpdate
):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        query = """
        UPDATE orders
        SET status = %s
        WHERE order_id = %s
        """

        cursor.execute(
            query,
            (
                order.status,
                order_id
            )
        )

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Order not found"
            )

        connection.commit()

        return {
            "message": "Order status updated successfully"
        }

    finally:
        cursor.close()
        connection.close()


# DELETE ORDER
@router.delete("/{order_id}")
def delete_order(order_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            DELETE FROM orders
            WHERE order_id = %s
            """,
            (order_id,)
        )

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Order not found"
            )

        connection.commit()

        return {
            "message": "Order deleted successfully"
        }

    finally:
        cursor.close()
        connection.close()