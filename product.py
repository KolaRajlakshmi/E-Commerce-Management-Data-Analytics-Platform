from fastapi import APIRouter, HTTPException
from connection import get_connection
from schema.product import ProductCreate, ProductUpdate

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


# CREATE PRODUCT
@router.post("/")
def create_product(product: ProductCreate):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        query = """
        INSERT INTO products
        (
            category_id,
            name,
            description,
            price,
            stock,
            image_url,
            status
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (
                product.category_id,
                product.name,
                product.description,
                product.price,
                product.stock,
                product.image_url,
                product.status
            )
        )

        connection.commit()

        return {
            "message": "Product created successfully",
            "product_id": cursor.lastrowid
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


# GET ALL PRODUCTS
@router.get("/")
def get_products():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        query = """
        SELECT
            p.product_id,
            p.name,
            p.description,
            p.price,
            p.stock,
            p.image_url,
            p.status,
            p.created_at,
            c.category_name
        FROM products p
        LEFT JOIN categories c
            ON p.category_id = c.category_id
        """

        cursor.execute(query)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# GET PRODUCT BY ID
@router.get("/{product_id}")
def get_product(product_id: int):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        query = """
        SELECT
            p.*,
            c.category_name
        FROM products p
        LEFT JOIN categories c
            ON p.category_id = c.category_id
        WHERE p.product_id = %s
        """

        cursor.execute(query, (product_id,))

        product = cursor.fetchone()

        if not product:
            raise HTTPException(
                status_code=404,
                detail="Product not found"
            )

        return product

    finally:
        cursor.close()
        connection.close()


# UPDATE PRODUCT
@router.put("/{product_id}")
def update_product(
    product_id: int,
    product: ProductUpdate
):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        query = """
        UPDATE products
        SET
            category_id = %s,
            name = %s,
            description = %s,
            price = %s,
            stock = %s,
            image_url = %s,
            status = %s
        WHERE product_id = %s
        """

        cursor.execute(
            query,
            (
                product.category_id,
                product.name,
                product.description,
                product.price,
                product.stock,
                product.image_url,
                product.status,
                product_id
            )
        )

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Product not found"
            )

        connection.commit()

        return {
            "message": "Product updated successfully"
        }

    finally:
        cursor.close()
        connection.close()


# DELETE PRODUCT
@router.delete("/{product_id}")
def delete_product(product_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            DELETE FROM products
            WHERE product_id = %s
            """,
            (product_id,)
        )

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Product not found"
            )

        connection.commit()

        return {
            "message": "Product deleted successfully"
        }

    finally:
        cursor.close()
        connection.close()