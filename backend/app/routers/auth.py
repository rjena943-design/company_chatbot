from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from pwdlib import PasswordHash

from backend.app.database import get_db


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


password_hash = PasswordHash.recommended()


class LoginRequest(BaseModel):
    employee_id: str
    password: str


@router.post("/login")
def login(data: LoginRequest):

    db = get_db()

    if not db:
        raise HTTPException(
            status_code=500,
            detail="Database connection failed"
        )

    try:

        cursor = db.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT
                id,
                employee_id,
                name,
                email,
                password_hash,
                department,
                role,
                is_active
            FROM employees
            WHERE employee_id = %s
            """,
            (data.employee_id,)
        )

        employee = cursor.fetchone()

        cursor.close()
        db.close()

        if not employee:

            raise HTTPException(
                status_code=401,
                detail="Invalid employee ID or password"
            )

        if not employee["is_active"]:

            raise HTTPException(
                status_code=403,
                detail="Employee account is inactive"
            )

        if not password_hash.verify(
            data.password,
            employee["password_hash"]
        ):

            raise HTTPException(
                status_code=401,
                detail="Invalid employee ID or password"
            )

        return {
            "status": "success",
            "message": "Login successful",
            "employee": {
                "id": employee["id"],
                "employee_id": employee["employee_id"],
                "name": employee["name"],
                "email": employee["email"],
                "department": employee["department"],
                "role": employee["role"]
            }
        }

    except HTTPException:
        raise

    except Exception as error:

        if db:
            db.close()

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )