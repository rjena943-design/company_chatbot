import mysql.connector
from mysql.connector import Error


# ==========================================
# DATABASE CONFIGURATION
# ==========================================

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Rsss@4344",
    "database": "company_chatbot"
}


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_db():

    try:

        conn = mysql.connector.connect(
            **DB_CONFIG
        )

        return conn

    except Error as error:

        print("Database connection error:")
        print(error)

        return None


# ==========================================
# TEST DATABASE CONNECTION
# ==========================================

def test_connection():

    conn = get_db()

    if not conn:

        print()
        print("================================")
        print("MySQL connection FAILED")
        print("================================")
        return

    try:

        cursor = conn.cursor()

        cursor.execute(
            "SELECT DATABASE()"
        )

        result = cursor.fetchone()

        print()
        print("================================")
        print("MySQL connection successful!")
        print("Database:", result[0])
        print("================================")
        print()

        cursor.close()
        conn.close()

    except Error as error:

        print()
        print("================================")
        print("Database query FAILED")
        print("Error:", error)
        print("================================")
        print()


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    test_connection()