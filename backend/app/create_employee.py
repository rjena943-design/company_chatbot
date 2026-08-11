from getpass import getpass

from pwdlib import PasswordHash

from backend.app.database import get_db


password_hash = PasswordHash.recommended()


def create_employee():

    print()
    print("================================")
    print(" Create Company Employee")
    print("================================")

    employee_id = input("Employee ID: ").strip()
    name = input("Employee Name: ").strip()
    email = input("Email: ").strip()
    department = input("Department: ").strip()
    role = input("Role [employee]: ").strip() or "employee"

    password = getpass("Password: ")
    confirm_password = getpass("Confirm Password: ")

    if password != confirm_password:
        print("ERROR: Passwords do not match.")
        return

    if not employee_id or not name or not email or not password:
        print("ERROR: Required fields are missing.")
        return

    hashed_password = password_hash.hash(password)

    db = get_db()

    if not db:
        print("ERROR: Database connection failed.")
        return

    try:

        cursor = db.cursor()

        sql = """
            INSERT INTO employees
            (
                employee_id,
                name,
                email,
                password_hash,
                department,
                role,
                is_active
            )
            VALUES
            (
                %s, %s, %s, %s, %s, %s, %s
            )
        """

        values = (
            employee_id,
            name,
            email,
            hashed_password,
            department,
            role,
            True
        )

        cursor.execute(sql, values)

        db.commit()

        print()
        print("================================")
        print("Employee created successfully!")
        print("Employee ID:", employee_id)
        print("Name:", name)
        print("Role:", role)
        print("================================")

        cursor.close()
        db.close()

    except Exception as error:

        db.rollback()
        db.close()

        print()
        print("================================")
        print("Employee creation FAILED")
        print("Error:", error)
        print("================================")


if __name__ == "__main__":
    create_employee()