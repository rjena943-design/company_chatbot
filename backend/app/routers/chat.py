from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from backend.app.database import get_db


router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


class ChatRequest(BaseModel):
    employee_id: int
    message: str


@router.post("")
def send_message(data: ChatRequest):

    if not data.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    db = get_db()

    if not db:
        raise HTTPException(
            status_code=500,
            detail="Database connection failed"
        )

    try:

        cursor = db.cursor(dictionary=True)

        # --------------------------------
        # CHECK EMPLOYEE
        # --------------------------------

        cursor.execute(
            """
            SELECT id, name
            FROM employees
            WHERE id = %s
              AND is_active = 1
            """,
            (data.employee_id,)
        )

        employee = cursor.fetchone()

        if not employee:

            cursor.close()
            db.close()

            raise HTTPException(
                status_code=401,
                detail="Employee not found"
            )

        # --------------------------------
        # CHECK MESSAGE
        # --------------------------------

        message_lower = data.message.strip().lower()

        image_url = None

        # --------------------------------
        # HR POLICY
        # --------------------------------

        if (
            "hr policy" in message_lower
            or "hr policies" in message_lower
            or "human resource policy" in message_lower
            or "human resources policy" in message_lower
        ):

            response = "Here is the Human Resource Policy."

            image_url = "/images/hr_policy.png"

        else:

            response = (
                f"Hello {employee['name']}, "
                f"I received your question: "
                f"{data.message}"
            )

        # --------------------------------
        # SAVE CHAT
        # --------------------------------

        cursor.execute(
            """
            INSERT INTO chat_messages
            (
                employee_id,
                message,
                response
            )
            VALUES
            (
                %s,
                %s,
                %s
            )
            """,
            (
                employee["id"],
                data.message,
                response
            )
        )

        db.commit()

        cursor.close()
        db.close()

        # --------------------------------
        # RETURN RESPONSE
        # --------------------------------

        return {
            "status": "success",
            "message": data.message,
            "response": response,
            "image_url": image_url
        }

    except HTTPException:
        raise

    except Exception as error:

        db.rollback()
        db.close()

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )