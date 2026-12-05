import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

configuration = {
    "host": os.getenv("DB_HOST"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "database": os.getenv("DB_NAME")
}


def get_connection():
    connection = mysql.connector.connect(**configuration)
    return connection