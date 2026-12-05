from fastapi import APIRouter, HTTPException
from connection import get_connection
from schema.user import UserCreate, UserUpdate

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


# CREATE USER
@router.post("/")
def create_user(user: UserCreate):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
        INSERT INTO users
        (
            user_id,
            name,
            email,
            password,
            phone,
            role,
            created_at
        )
        VALUES (%s, %s, %s, %s, %s, %s, NOW())
        """

        values = (
            user.user_id,
            user.name,
            user.email,
            user.password,
            user.phone,
            user.role
        )

        cursor.execute(query, values)
        connection.commit()

        return {
            "message": "User created successfully",
            "user_id": user.user_id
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


# GET ALL USERS
@router.get("/")
def get_users():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                user_id,
                name,
                email,
                phone,
                role,
                created_at
            FROM users
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# GET USER BY ID
@router.get("/{user_id}")
def get_user(user_id: int):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                user_id,
                name,
                email,
                phone,
                role,
                created_at
            FROM users
            WHERE user_id = %s
        """, (user_id,))

        user = cursor.fetchone()

        if not user:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        return user

    finally:
        cursor.close()
        connection.close()


# UPDATE USER
@router.put("/{user_id}")
def update_user(
    user_id: int,
    user: UserUpdate
):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
        UPDATE users
        SET
            name = %s,
            email = %s,
            phone = %s,
            role = %s
        WHERE user_id = %s
        """

        cursor.execute(
            query,
            (
                user.name,
                user.email,
                user.phone,
                user.role,
                user_id
            )
        )

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        connection.commit()

        return {
            "message": "User updated successfully"
        }

    finally:
        cursor.close()
        connection.close()


# DELETE USER
@router.delete("/{user_id}")
def delete_user(user_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "DELETE FROM users WHERE user_id = %s",
            (user_id,)
        )

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        connection.commit()

        return {
            "message": "User deleted successfully"
        }

    finally:
        cursor.close()
        connection.close()