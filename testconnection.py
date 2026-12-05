import mysql.connector
from ecommerce import config

try:
    connection = mysql.connector.connect(**config)

    if connection.is_connected():
        print("MySQL connection successful!")

except mysql.connector.Error as e:
    print("Error:", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        connection.close()
        print("MySQL connection closed.")


