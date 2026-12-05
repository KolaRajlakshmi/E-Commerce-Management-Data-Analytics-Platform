from fastapi import APIRouter, HTTPException
from connection import get_connection
from schema.review import ReviewCreate

router = APIRouter(
    prefix="/reviews",
    tags=["Reviews"]
)


# CREATE REVIEW
@router.post("/")
def create_review(review: ReviewCreate):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        query = """
        INSERT INTO reviews
        (
            user_id,
            product_id,
            rating,
            comment,
            created_at
        )
        VALUES (%s, %s, %s, %s, NOW())
        """

        cursor.execute(
            query,
            (
                review.user_id,
                review.product_id,
                review.rating,
                review.comment
            )
        )

        connection.commit()

        return {
            "message": "Review created successfully",
            "review_id": cursor.lastrowid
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


# GET ALL REVIEWS
@router.get("/")
def get_reviews():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        query = """
        SELECT
            r.review_id,
            r.user_id,
            u.name AS user_name,
            r.product_id,
            p.name AS product_name,
            r.rating,
            r.comment,
            r.created_at
        FROM reviews r
        JOIN users u
            ON r.user_id = u.user_id
        JOIN products p
            ON r.product_id = p.product_id
        """

        cursor.execute(query)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# GET REVIEWS FOR A PRODUCT
@router.get("/product/{product_id}")
def get_product_reviews(product_id: int):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        query = """
        SELECT
            r.review_id,
            r.user_id,
            u.name AS user_name,
            r.product_id,
            p.name AS product_name,
            r.rating,
            r.comment,
            r.created_at
        FROM reviews r
        JOIN users u
            ON r.user_id = u.user_id
        JOIN products p
            ON r.product_id = p.product_id
        WHERE r.product_id = %s
        """

        cursor.execute(query, (product_id,))

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# DELETE REVIEW
@router.delete("/{review_id}")
def delete_review(review_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            DELETE FROM reviews
            WHERE review_id = %s
            """,
            (review_id,)
        )

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Review not found"
            )

        connection.commit()

        return {
            "message": "Review deleted successfully"
        }

    finally:
        cursor.close()
        connection.close()