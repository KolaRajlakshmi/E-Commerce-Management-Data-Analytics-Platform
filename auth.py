from fastapi import APIRouter, HTTPException
from connection import get_connection
from schema.auth import LoginRequest

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/login")
def login(login_data: LoginRequest):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        query = """
        SELECT
            user_id,
            name,
            email,
            phone,
            role
        FROM users
        WHERE email = %s
        AND password = %s
        """

        cursor.execute(
            query,
            (
                login_data.email,
                login_data.password
            )
        )

        user = cursor.fetchone()

        if not user:
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password"
            )

        return {
            "message": "Login successful",
            "user": user
        }

    finally:
        cursor.close()
        connection.close()